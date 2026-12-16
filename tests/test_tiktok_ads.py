"""TikTok Ads (the customer's own TikTok ad account).

Each method sends the request the API expects, and what TikTok has not granted
Upload-Post (spark/authorize-post, the boost of the profile's own post) stays
out. No network: the session is patched.

Run with: python -m unittest discover -s tests
"""

import os
import unittest
from unittest.mock import MagicMock, patch

from upload_post import UploadPostClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://api.upload-post.com/api/uploadposts/ads/tiktok"
SHIPPED = ""
for name in ("upload_post/api_client.py", "README.md", "CHANGELOG.md"):
    with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        SHIPPED += fh.read()

METHODS = [
    "start_tiktok_ads_connection", "list_tiktok_ads_grant_advertisers", "list_tiktok_ads_accounts",
    "connect_tiktok_ads_account", "disconnect_tiktok_ads_account", "get_tiktok_ads_account", "boost_tiktok_post",
    "list_tiktok_spark_posts", "pause_tiktok_campaign", "resume_tiktok_campaign", "delete_tiktok_campaign",
    "pause_tiktok_adgroup", "resume_tiktok_adgroup", "delete_tiktok_adgroup", "pause_tiktok_ad", "resume_tiktok_ad",
    "delete_tiktok_ad", "list_tiktok_ads_locations", "list_tiktok_ads_interests", "list_tiktok_campaigns",
    "create_tiktok_campaign", "list_tiktok_adgroups", "create_tiktok_adgroup", "list_tiktok_ads", "create_tiktok_ad",
    "get_tiktok_ads_insights", "get_tiktok_campaign_insights", "get_tiktok_adgroup_insights", "get_tiktok_ad_insights",
    "upload_tiktok_video_creative", "upload_tiktok_image_creative", "list_tiktok_ads_identities",
    "list_tiktok_ads_audiences", "create_tiktok_customer_file_audience", "create_tiktok_lookalike_audience",
    "update_tiktok_campaign", "update_tiktok_ad_group", "update_tiktok_ad", "delete_tiktok_audience",
]


class TestTiktokAds(unittest.TestCase):
    def setUp(self):
        self.client = UploadPostClient("k")
        response = MagicMock()
        response.json.return_value = {"success": True}
        response.raise_for_status.return_value = None
        self.request = patch.object(self.client.session, "request", return_value=response).start()
        self.addCleanup(patch.stopall)

    def sent(self, i=-1):
        args, kwargs = self.request.call_args_list[i]
        return args[0], args[1], kwargs

    def test_every_operation_has_a_method_none_marked_not_generally_available(self):
        self.assertEqual(len(METHODS), 39)
        for name in METHODS:
            with self.subTest(method=name):
                self.assertTrue(callable(getattr(UploadPostClient, name, None)), name)
        ops = [op_id for op_id, (_, route, meta) in UploadPostClient._OPENAPI_OPERATIONS.items()
               if route.startswith("/uploadposts/ads/tiktok")]
        # The full TikTok Marketing API surface (reports, measurement, Smart+, catalogs,
        # commerce, creatives, account, engagement, Business Center) is generated too.
        self.assertEqual(len(ops), 410)
        for op_id in ops:
            self.assertNotIn("na", UploadPostClient._OPENAPI_OPERATIONS[op_id][2], op_id)

    def test_no_spark_authorization_of_the_own_post(self):
        self.assertFalse(hasattr(UploadPostClient, "authorize_tiktok_post_for_spark_ads"))
        self.assertNotIn("authorizeTiktokPostForSparkAds", UploadPostClient._OPENAPI_OPERATIONS)
        self.assertNotIn("authorization_days", UploadPostClient._OPENAPI_OPERATIONS["boostTiktokPost"][2]["b"])
        for text in ("spark/authorize-post", "tiktok_spark_scope_missing", "Spark Ads permission", "own TikTok account"):
            self.assertNotIn(text, SHIPPED, text)

    def test_boost_sends_a_json_body_with_the_post_of_the_linked_account(self):
        self.client.boost_tiktok_post(
            "reach", {"amount": 20, "type": "daily"}, {"countries": ["ES"], "age_min": 18},
            profile_username="my-profile", identity_id="5f39abca-0000-4000-8000-000000000001",
            post_id="7311111111111111111", pause_all_levels=True, idempotency_key="boost-1")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/boost"))
        self.assertEqual(kwargs["json"], {
            "goal": "reach", "budget": {"amount": 20, "type": "daily"}, "targeting": {"countries": ["ES"], "age_min": 18},
            "profile_username": "my-profile", "identity_id": "5f39abca-0000-4000-8000-000000000001",
            "post_id": "7311111111111111111", "pause_all_levels": True, "idempotency_key": "boost-1",
        })

    def test_spark_posts_of_an_identity_go_in_the_query(self):
        self.client.list_tiktok_spark_posts(identity_id="id-1", cursor="1732700000000", count=20)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("GET", f"{BASE}/spark/posts"))
        self.assertEqual(kwargs["params"], {"identity_id": "id-1", "cursor": "1732700000000", "count": 20})

    def test_create_campaign_adgroup_and_ad(self):
        self.client.create_tiktok_campaign("Summer", "video_views", profile_username="my-profile")
        self.client.create_tiktok_adgroup("c1", "ES", "video_views", {"amount": 25}, {"countries": ["ES"]})
        self.client.create_tiktok_ad("g1", "Ad", identity_id="id-1", post_id="p1",
                                     landing_page_url="https://example.com", call_to_action="SHOP_NOW")
        calls = [self.sent(i)[:2] for i in range(3)]
        self.assertEqual(calls, [("POST", f"{BASE}/campaigns"), ("POST", f"{BASE}/adgroups"), ("POST", f"{BASE}/ads")])
        self.assertEqual(self.sent(0)[2]["json"], {"name": "Summer", "goal": "video_views", "profile_username": "my-profile"})
        self.assertEqual(self.sent(1)[2]["json"]["campaign_id"], "c1")
        self.assertEqual(self.sent(2)[2]["json"], {
            "adgroup_id": "g1", "name": "Ad", "identity_id": "id-1", "post_id": "p1",
            "landing_page_url": "https://example.com", "call_to_action": "SHOP_NOW",
        })

    def test_pause_resume_delete_put_the_id_in_the_path(self):
        self.client.pause_tiktok_campaign("18001", advertiser_id="7300")
        self.client.resume_tiktok_adgroup("18002", profile_username="my-profile")
        self.client.delete_tiktok_ad("18003", confirm=True)
        self.assertEqual([self.sent(i)[:2] for i in range(3)], [
            ("POST", f"{BASE}/campaigns/18001/pause"), ("POST", f"{BASE}/adgroups/18002/resume"),
            ("POST", f"{BASE}/ads/18003/delete"),
        ])
        self.assertEqual(self.sent(0)[2]["json"], {"advertiser_id": "7300"})
        self.assertEqual(self.sent(2)[2]["json"], {"confirm": True})

    def test_update_ad_group_is_a_patch(self):
        self.client.update_tiktok_ad_group("18002", budget=40)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("PATCH", f"{BASE}/adgroups/18002"))
        self.assertEqual(kwargs["json"], {"budget": 40})

    def test_campaign_insights_by_day(self):
        self.client.get_tiktok_campaign_insights("18001", start_date="2026-11-18", end_date="2026-11-24", breakdown="day")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("GET", f"{BASE}/campaigns/18001/insights"))
        self.assertEqual(kwargs["params"], {"start_date": "2026-11-18", "end_date": "2026-11-24", "breakdown": "day"})

    def test_disconnect_sends_the_profile_in_the_query(self):
        self.client.disconnect_tiktok_ads_account("7300", profile_username="my-profile")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("DELETE", f"{BASE}/accounts/7300"))
        self.assertEqual(kwargs["params"], {"profile_username": "my-profile"})
        self.assertIsNone(kwargs.get("json"))


if __name__ == "__main__":
    unittest.main()


class TestTiktokAdsGateway(unittest.TestCase):
    """Any TikTok Marketing API endpoint through /uploadposts/ads/tiktok/api/<endpoint>."""

    def setUp(self):
        self.client = UploadPostClient("k")
        response = MagicMock()
        response.json.return_value = {"success": True, "data": {}}
        response.raise_for_status.return_value = None
        self.request = patch.object(self.client.session, "request", return_value=response).start()
        self.addCleanup(patch.stopall)

    def sent(self, i=-1):
        args, kwargs = self.request.call_args_list[i]
        return args[0], args[1], kwargs

    def test_get_goes_to_the_endpoint_with_the_account_header_and_json_encoded_objects(self):
        self.client.tiktok_ads_api(
            "get", "/open_api/v1.3/campaign/get/", advertiser_id="7300", profile_username="my-profile",
            params={"filtering": {"campaign_ids": ["1", "2"]}, "fields": ["campaign_id"], "page": 2, "skip": None})
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("GET", f"{BASE}/api/campaign/get/"))
        self.assertEqual(kwargs["headers"]["X-Ads-Account-Id"], "7300")
        self.assertEqual(kwargs["params"], {
            "profile_username": "my-profile", "filtering": '{"campaign_ids": ["1", "2"]}',
            "fields": '["campaign_id"]', "page": 2})

    def test_post_sends_tiktok_fields_untouched_plus_confirm_and_idempotency_key(self):
        self.client.tiktok_ads_api(
            "POST", "campaign/status/update", body={"campaign_ids": ["1"], "operation_status": "DELETE"},
            confirm=True, idempotency_key="k-1")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/api/campaign/status/update/"))
        self.assertEqual(kwargs["json"], {
            "campaign_ids": ["1"], "operation_status": "DELETE", "confirm": True, "idempotency_key": "k-1"})
        self.assertNotIn("X-Ads-Account-Id", kwargs.get("headers") or {})

    def test_post_with_query_params_and_files_is_multipart(self):
        self.client.tiktok_ads_api(
            "POST", "file/image/ad/upload", params={"dry": 1},
            body={"upload_type": "UPLOAD_BY_FILE", "image_signature": "abc"}, files={"image_file": b"x"})
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/api/file/image/ad/upload/?dry=1"))
        self.assertIn(("upload_type", "UPLOAD_BY_FILE"), kwargs["data"])
        self.assertEqual(kwargs["files"], [("image_file", ("image_file", b"x"))])

    def test_bad_method_or_endpoint_fails_before_any_request(self):
        from upload_post import UploadPostError
        with self.assertRaisesRegex(UploadPostError, "GET' or 'POST"):
            self.client.tiktok_ads_api("DELETE", "campaign/get")
        for endpoint in ("/", "", "campaign/../oauth2"):
            with self.assertRaisesRegex(UploadPostError, "endpoint is required"):
                self.client.tiktok_ads_api("GET", endpoint)
        with self.assertRaisesRegex(UploadPostError, "takes params"):
            self.client.tiktok_ads_api("GET", "campaign/get", body={"a": 1})
        self.request.assert_not_called()

    def test_list_operations_and_capabilities(self):
        self.client.list_tiktok_ads_operations(area="reporting", q="report")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url, kwargs["params"]), ("GET", f"{BASE}/api", {"area": "reporting", "q": "report"}))
        self.client.get_tiktok_ads_capabilities(advertiser_id="7300", profile_username="p")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url, kwargs["params"]), ("GET", f"{BASE}/capabilities", {"profile_username": "p"}))
        self.assertEqual(kwargs["headers"]["X-Ads-Account-Id"], "7300")


class TestTiktokAdsTypedMethods(unittest.TestCase):
    """The generated methods of the full TikTok Ads API (one per kind of request)."""

    def setUp(self):
        self.client = UploadPostClient("k")
        response = MagicMock()
        response.json.return_value = {"success": True}
        response.raise_for_status.return_value = None
        self.request = patch.object(self.client.session, "request", return_value=response).start()
        self.addCleanup(patch.stopall)

    def sent(self, i=-1):
        args, kwargs = self.request.call_args_list[i]
        return args[0], args[1], kwargs

    def test_path_parameters_go_in_the_url_the_rest_in_the_query(self):
        self.client.get_tiktok_ads_catalog("7400000000000000001", "7300000000000000009", advertiser_id="7300")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("GET", f"{BASE}/catalogs/7400000000000000001"))
        self.assertEqual(kwargs["params"], {"bc_id": "7300000000000000009", "advertiser_id": "7300"})

    def test_query_parameters_the_api_reads_as_json_take_the_list_itself(self):
        self.client.get_tiktok_ads_creative_report(
            "VIDEO", start_date="2026-12-01", end_date="2026-12-07",
            metrics_fields=["spend", "impressions"], filtering={"material_ids": ["1"]}, page=2)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("GET", f"{BASE}/reports/creative"))
        self.assertEqual(kwargs["params"], {
            "material_type": "VIDEO", "start_date": "2026-12-01", "end_date": "2026-12-07",
            "metrics_fields": '["spend", "impressions"]', "filtering": '{"material_ids": ["1"]}', "page": 2,
        })

    def test_a_create_sends_tiktok_fields_untouched_in_a_json_body(self):
        self.client.create_tiktok_ads_smart_plus_campaign(
            "WEB_CONVERSIONS", "Sales Q1", advertiser_id="7300", budget_mode="BUDGET_MODE_DAY", idempotency_key="sp-1")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/smart-plus/campaigns"))
        self.assertEqual(kwargs["json"], {
            "objective_type": "WEB_CONVERSIONS", "campaign_name": "Sales Q1", "advertiser_id": "7300",
            "budget_mode": "BUDGET_MODE_DAY", "idempotency_key": "sp-1",
        })

    def test_a_local_file_is_uploaded_as_multipart(self):
        self.client.upload_tiktok_ads_file("image", advertiser_id="7300", file=b"png")
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/files"))
        self.assertIn(("content_type", "image"), kwargs["data"])
        self.assertEqual(kwargs["files"], [("file", ("file", b"png"))])
        self.assertNotIn("json", kwargs)

    def test_deletes_and_money_operations_carry_confirm_in_the_body(self):
        self.client.delete_tiktok_ads_catalog("74", "73", confirm=True)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url, kwargs["json"]), ("POST", f"{BASE}/catalogs/74/delete", {"bc_id": "73", "confirm": True}))
        self.client.transfer_tiktok_ads_business_center_funds(
            "73", "RECHARGE", advertiser_id="7300", cash_amount=10, confirm=True)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/business-centers/73/transfer"))
        self.assertEqual(kwargs["params"], {"advertiser_id": "7300"})
        self.assertEqual(kwargs["json"], {"transfer_type": "RECHARGE", "cash_amount": 10, "confirm": True})

    def test_operation_ids_named_tiktok_ads_verb_get_verb_first_method_names(self):
        for name in ("update_tiktok_ads_account", "list_tiktok_ads_business_center_asset_groups",
                     "transfer_tiktok_ads_business_center_funds", "pause_tiktok_ads_smart_plus_campaign"):
            self.assertTrue(callable(getattr(UploadPostClient, name, None)), name)
        for name in ("tiktok_ads_update_account", "tiktok_ads_list_bc_asset_groups", "tiktok_ads_business_center_transfer"):
            self.assertFalse(hasattr(UploadPostClient, name), name)


class TestTiktokAdsJsonOrFile(unittest.TestCase):
    """Answers that are JSON or a file (a task's status, then its file)."""

    def setUp(self):
        self.client = UploadPostClient("k")
        self.request = patch.object(self.client.session, "request").start()
        self.addCleanup(patch.stopall)

    def answer(self, content_type, content):
        response = MagicMock()
        response.headers = {"Content-Type": content_type}
        response.content = content
        response.text = content.decode("utf-8", "replace")
        response.json.side_effect = lambda: __import__("json").loads(content)
        response.raise_for_status.return_value = None
        self.request.return_value = response

    def test_a_task_status_is_json_the_finished_task_is_the_file(self):
        self.answer("application/json; charset=utf-8", b'{"success": true, "data": {"status": "PROCESSING"}}')
        status = self.client.get_tiktok_ads_business_center_invoice_task(bc_id="7300", task_id="9")
        self.assertEqual(status, {"success": True, "data": {"status": "PROCESSING"}})

        self.answer("application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", b"PK\x03\x04xlsx")
        self.assertEqual(self.client.get_tiktok_ads_business_center_invoice_task(bc_id="7300", task_id="9"),
                         b"PK\x03\x04xlsx")

        self.answer("text/csv", b"Budget changes,0\n")
        self.assertEqual(self.client.download_tiktok_ads_change_log_task(task_id="5"), "Budget changes,0\n")

    def test_the_gateway_gives_the_file_of_a_download_operation(self):
        self.answer("application/octet-stream", b"\x00\x01bytes")
        self.assertEqual(self.client.tiktok_ads_api("GET", "report/task/download", params={"task_id": "1"}),
                         b"\x00\x01bytes")
        self.answer("application/json", b'{"success": true, "data": {"list": []}}')
        self.assertEqual(self.client.tiktok_ads_api("GET", "campaign/get"), {"success": True, "data": {"list": []}})
