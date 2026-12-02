"""Pinterest Ads (the customer's own Pinterest ad account).

Each method sends the request the API expects, the ad account goes as
ad_account_id (the API also reads it from the X-Ads-Account-Id header), and the
gateway keeps Pinterest's paths and bodies. No network: the session is patched.

Run with: python -m unittest discover -s tests
"""

import unittest
from unittest.mock import MagicMock, patch

from upload_post import UploadPostClient

BASE = "https://api.upload-post.com/api/uploadposts/ads/pinterest"
LEVELS = [("campaign", "campaigns"), ("ad_group", "ad-groups"), ("ad", "ads")]
METHODS = [
    "start_pinterest_ads_connection", "list_pinterest_ads_grant_accounts", "list_pinterest_ads_accounts",
    "connect_pinterest_ads_account", "disconnect_pinterest_ads_account", "get_pinterest_ads_account",
    "list_pinterest_campaigns", "create_pinterest_campaigns", "list_pinterest_ad_groups", "create_pinterest_ad_groups",
    "list_pinterest_ads", "create_pinterest_ads",
    *[f"{verb}_pinterest_{level}" for level, _ in LEVELS for verb in ("update", "pause", "resume", "archive")],
    "get_pinterest_ads_insights", "list_pinterest_ads_pins", "describe_pinterest_ads_api", "get_pinterest_ads_api",
    "post_pinterest_ads_api", "patch_pinterest_ads_api", "delete_pinterest_ads_api",
]


class TestPinterestAds(unittest.TestCase):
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
        self.assertEqual(len(METHODS), 31)
        for name in METHODS:
            with self.subTest(method=name):
                self.assertTrue(callable(getattr(UploadPostClient, name, None)), name)
        ops = [op_id for op_id, (_, route, meta) in UploadPostClient._OPENAPI_OPERATIONS.items()
               if route.startswith("/uploadposts/ads/pinterest")]
        self.assertEqual(len(ops), 31)
        for op_id in ops:
            self.assertNotIn("na", UploadPostClient._OPENAPI_OPERATIONS[op_id][2], op_id)

    def test_create_campaign_posts_one_campaign_with_the_account_in_the_query(self):
        self.client.create_pinterest_campaigns(ad_account_id="549755885175", name="Spring sale",
                                               objective_type="AWARENESS", daily_spend_cap=25000000)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("POST", f"{BASE}/campaigns"))
        self.assertEqual(kwargs["params"], {"ad_account_id": "549755885175"})
        self.assertEqual(kwargs["json"], {"name": "Spring sale", "objective_type": "AWARENESS", "daily_spend_cap": 25000000})

    def test_create_ad_groups_and_ads_take_items(self):
        self.client.create_pinterest_ad_groups(profile_username="my-profile",
                                               items=[{"campaign_id": "c1", "name": "ES", "billable_event": "IMPRESSION"}])
        self.client.create_pinterest_ads(items=[{"ad_group_id": "g1", "pin_id": "813", "creative_type": "VIDEO"}])
        self.assertEqual([self.sent(i)[:2] for i in range(2)], [("POST", f"{BASE}/ad-groups"), ("POST", f"{BASE}/ads")])
        self.assertEqual(self.sent(0)[2]["json"], {
            "profile_username": "my-profile", "items": [{"campaign_id": "c1", "name": "ES", "billable_event": "IMPRESSION"}]})
        self.assertEqual(self.sent(1)[2]["json"]["items"][0]["creative_type"], "VIDEO")

    def test_pause_resume_archive_pick_the_account_in_the_query(self):
        for level, path in LEVELS:
            for verb in ("pause", "resume", "archive"):
                with self.subTest(level=level, verb=verb):
                    getattr(self.client, f"{verb}_pinterest_{level}")("x1", ad_account_id="549755885175",
                                                                       profile_username="my-profile")
                    method, url, kwargs = self.sent()
                    self.assertEqual((method, url), ("POST", f"{BASE}/{path}/x1/{verb}"))
                    self.assertEqual(kwargs["params"], {"ad_account_id": "549755885175", "profile_username": "my-profile"})

    def test_update_sends_only_the_fields_to_change(self):
        self.client.update_pinterest_ad_group("g1", ad_account_id="549755885175", bid_in_micro_currency=800000)
        method, url, kwargs = self.sent()
        self.assertEqual((method, url), ("PATCH", f"{BASE}/ad-groups/g1"))
        self.assertEqual(kwargs["params"], {"ad_account_id": "549755885175"})
        self.assertEqual(kwargs["json"], {"bid_in_micro_currency": 800000})

    def test_lists_insights_and_pins_read_filters_in_the_query(self):
        self.client.list_pinterest_ads(ad_account_id="549755885175", entity_statuses=["ACTIVE", "PAUSED"], page_size=50)
        self.client.get_pinterest_ads_insights(level="campaign", ids="c1,c2", granularity="TOTAL")
        self.client.list_pinterest_ads_pins(page_size=100)
        self.assertEqual(self.sent(0)[1], f"{BASE}/ads")
        self.assertEqual(self.sent(0)[2]["params"], {"ad_account_id": "549755885175", "entity_statuses": "ACTIVE,PAUSED", "page_size": 50})
        self.assertEqual(self.sent(1)[2]["params"], {"level": "campaign", "ids": "c1,c2", "granularity": "TOTAL"})
        self.assertEqual(self.sent(2)[1:2], (f"{BASE}/pins",))

    def test_gateway_keeps_pinterest_paths_and_bodies(self):
        self.client.get_pinterest_ads_api("audiences", ad_account_id="549755885175", page_size=50)
        self.client.post_pinterest_ads_api("keywords", parent_id="g1", keywords=[{"value": "linen", "match_type": "PHRASE"}])
        self.client.delete_pinterest_ads_api("customer_lists", confirm=True)
        self.assertEqual(self.sent(0)[:2], ("GET", f"{BASE}/api/audiences"))
        self.assertEqual(self.sent(0)[2]["params"], {"ad_account_id": "549755885175", "page_size": 50})
        self.assertEqual(self.sent(1)[:2], ("POST", f"{BASE}/api/keywords"))
        self.assertEqual(self.sent(1)[2]["json"], {"parent_id": "g1", "keywords": [{"value": "linen", "match_type": "PHRASE"}]})
        self.assertEqual(self.sent(2)[:2], ("DELETE", f"{BASE}/api/customer_lists"))
        self.assertIn(self.sent(2)[2]["params"]["confirm"], (True, "true"))

    def test_connection(self):
        self.client.start_pinterest_ads_connection(profile_username="my-profile", redirect_url="https://example.com/done")
        self.client.list_pinterest_ads_grant_accounts("g_1")
        self.client.disconnect_pinterest_ads_account("549755885175", profile_username="my-profile")
        self.assertEqual(self.sent(0)[2]["json"], {"profile_username": "my-profile", "redirect_url": "https://example.com/done"})
        self.assertEqual(self.sent(1)[1], f"{BASE}/grants/g_1/ad-accounts")
        self.assertEqual(self.sent(2)[:2], ("DELETE", f"{BASE}/accounts/549755885175"))
        self.assertEqual(self.sent(2)[2]["params"], {"profile_username": "my-profile"})


if __name__ == "__main__":
    unittest.main()
