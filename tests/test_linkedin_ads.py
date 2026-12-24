"""LinkedIn Ads (the customer's own LinkedIn ad account).

There is a method per route of the spec, each one sends every field where the API
reads it, LinkedIn's own camelCase names reach the API as they are, deletes send
confirm, and a write is never sent twice. No network: the session is patched.

Run with: python -m unittest discover -s tests
"""

import json
import os
import re
import unittest
from unittest.mock import MagicMock, patch
from urllib.parse import quote

import requests

from upload_post import NULL, UploadPostClient, UploadPostError

PREFIX = "/uploadposts/ads/linkedin"
BASE = "https://api.upload-post.com/api" + PREFIX
METHODS = {
    "start_linkedin_ads_connection": "POST /connect",
    "list_linkedin_ads_grant_accounts": "GET /grants/{grant_id}/accounts",
    "list_linkedin_ads_accounts": "GET /accounts",
    "connect_linkedin_ads_account": "POST /accounts",
    "disconnect_linkedin_ads_account": "DELETE /accounts/{account_id}",
    "get_linkedin_ads_account": "GET /account",
    "update_linkedin_ads_account": "PATCH /account",
    "list_linkedin_ads_account_users": "GET /account/users",
    "set_linkedin_ads_account_user": "POST /account/users",
    "remove_linkedin_ads_account_user": "DELETE /account/users/{member_id}",
    "list_linkedin_ads_campaign_groups": "GET /campaign-groups",
    "create_linkedin_ads_campaign_group": "POST /campaign-groups",
    "get_linkedin_ads_campaign_group": "GET /campaign-groups/{object_id}",
    "update_linkedin_ads_campaign_group": "PATCH /campaign-groups/{object_id}",
    "delete_linkedin_ads_campaign_group": "DELETE /campaign-groups/{object_id}",
    "pause_linkedin_ads_campaign_group": "POST /campaign-groups/{object_id}/pause",
    "resume_linkedin_ads_campaign_group": "POST /campaign-groups/{object_id}/resume",
    "archive_linkedin_ads_campaign_group": "POST /campaign-groups/{object_id}/archive",
    "get_linkedin_ads_campaign_group_insights": "GET /campaign-groups/{object_id}/insights",
    "list_linkedin_ads_campaigns": "GET /campaigns",
    "create_linkedin_ads_campaign": "POST /campaigns",
    "get_linkedin_ads_campaign": "GET /campaigns/{object_id}",
    "update_linkedin_ads_campaign": "PATCH /campaigns/{object_id}",
    "delete_linkedin_ads_campaign": "DELETE /campaigns/{object_id}",
    "pause_linkedin_ads_campaign": "POST /campaigns/{object_id}/pause",
    "resume_linkedin_ads_campaign": "POST /campaigns/{object_id}/resume",
    "archive_linkedin_ads_campaign": "POST /campaigns/{object_id}/archive",
    "get_linkedin_ads_campaign_insights": "GET /campaigns/{object_id}/insights",
    "list_linkedin_ads_creatives": "GET /creatives",
    "create_linkedin_ads_creative": "POST /creatives",
    "get_linkedin_ads_creative": "GET /creatives/{object_id}",
    "update_linkedin_ads_creative": "PATCH /creatives/{object_id}",
    "delete_linkedin_ads_creative": "DELETE /creatives/{object_id}",
    "pause_linkedin_ads_creative": "POST /creatives/{object_id}/pause",
    "resume_linkedin_ads_creative": "POST /creatives/{object_id}/resume",
    "archive_linkedin_ads_creative": "POST /creatives/{object_id}/archive",
    "get_linkedin_ads_creative_insights": "GET /creatives/{object_id}/insights",
    "boost_linkedin_ads_post": "POST /boost",
    "get_linkedin_ads_insights": "GET /insights",
    "list_linkedin_ads_targeting_facets": "GET /targeting/facets",
    "search_linkedin_ads_targeting_entities": "GET /targeting/entities",
    "count_linkedin_ads_audience": "POST /targeting/audience-count",
    "get_linkedin_ads_budget_pricing": "POST /budget-pricing",
    "list_linkedin_ads_pages": "GET /pages",
    "list_linkedin_ads_page_posts": "GET /pages/{organization_id}/posts",
    "create_linkedin_ads_post": "POST /posts",
    "upload_linkedin_ads_image": "POST /images",
    "list_linkedin_ads_lead_forms": "GET /lead-forms",
    "create_linkedin_ads_lead_form": "POST /lead-forms",
    "get_linkedin_ads_lead_form": "GET /lead-forms/{form_id}",
    "update_linkedin_ads_lead_form": "PATCH /lead-forms/{form_id}",
    "list_linkedin_ads_leads": "GET /leads",
    "list_linkedin_ads_conversions": "GET /conversions",
    "create_linkedin_ads_conversion": "POST /conversions",
    "update_linkedin_ads_conversion": "PATCH /conversions/{conversion_id}",
    "associate_linkedin_ads_conversion": "POST /conversions/{conversion_id}/campaigns",
    "send_linkedin_ads_conversion_events": "POST /conversions/events",
}

CODEGEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "codegen")
with open(os.path.join(CODEGEN, "openapi.json"), encoding="utf-8") as _fh:
    SPEC = json.load(_fh)
with open(os.path.join(CODEGEN, "sdk-map.json"), encoding="utf-8") as _fh:
    EXTRA_FIELDS = json.load(_fh)["extra_fields"]


def resolve(node):
    while isinstance(node, dict) and "$ref" in node:
        target = SPEC
        for part in node["$ref"][2:].split("/"):
            target = target[part]
        node = target
    return node or {}


def spec_routes():
    """'VERB /path' -> query and body fields of every LinkedIn Ads route, from the
    spec and from sdk-map.json "extra_fields" (what the API takes and the spec does
    not list). {action} counts as one route per value (pause, resume, archive)."""
    routes = {}
    for path, item in SPEC["paths"].items():
        if not path.startswith(PREFIX + "/"):
            continue
        for verb, op in item.items():
            params = [resolve(p) for p in op.get("parameters", [])]
            schema = resolve(op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema"))
            fields = ({p["name"]: resolve(p["schema"]) for p in params if p["in"] == "query"},
                      {k: resolve(v) for k, v in {**schema.get("properties", {}),
                                                  **EXTRA_FIELDS.get(op["operationId"], {})}.items()})
            actions = next((p["schema"]["enum"] for p in params if p["name"] == "action"), [""])
            for action in actions:
                routes[f"{verb.upper()} {path[len(PREFIX):].replace('{action}', action)}"] = fields
    return routes


ROUTES = spec_routes()


def sample(name, schema):
    if schema.get("enum"):
        return schema["enum"][0]
    kind = schema.get("type")
    if kind in ("integer", "number"):
        return 5500000 if kind == "integer" else 12.5
    if kind == "boolean":
        return True
    if kind == "object":
        return {"someKey": "v", "other_key": 1}
    if kind == "array":
        return [{"someKey": "v", "other_key": 1}] if resolve(schema["items"])["type"] == "object" else ["v1", "v2"]
    return f"v_{name}"


class LinkedinAdsCase(unittest.TestCase):
    def setUp(self):
        self.client = UploadPostClient("k")
        response = MagicMock()
        response.json.return_value = {"success": True}
        response.raise_for_status.return_value = None
        self.request = patch.object(self.client.session, "request", return_value=response).start()
        self.addCleanup(patch.stopall)

    def sent(self, i=-1):
        args, kwargs = self.request.call_args_list[i]
        return args[0], args[1].replace(BASE, ""), kwargs


class TestCoversTheSpec(LinkedinAdsCase):
    def test_every_route_has_its_method_and_no_method_is_left_without_a_route(self):
        self.assertEqual(sorted(METHODS.values()), sorted(ROUTES))
        self.assertEqual(len(METHODS), 57)
        table = [f"{verb} {route[len(PREFIX):]}" for verb, route, _ in UploadPostClient._OPENAPI_OPERATIONS.values()
                 if route.startswith(PREFIX + "/")]
        self.assertEqual(sorted(table), sorted(METHODS.values()))
        for name in METHODS:
            self.assertTrue(callable(getattr(UploadPostClient, name, None)), name)
            self.assertNotIn("Not generally available", getattr(UploadPostClient, name).__doc__, name)
        extra = [n for n in dir(UploadPostClient) if re.search(r"linkedin_ads", n) and n not in METHODS]
        self.assertEqual(extra, [])

    def test_every_method_sends_every_field(self):
        for name, route in METHODS.items():
            with self.subTest(method=name):
                verb, path = route.split(" ")
                query, body = ROUTES[route]
                ids = {p: f"id {p}" for p in re.findall(r"\{(\w+)\}", path)}
                values = {k: sample(k, s) for k, s in {**query, **body}.items()}
                getattr(self.client, name)(**ids, **values)
                sent_verb, url, kwargs = self.sent()
                for p, value in ids.items():
                    path = path.replace("{%s}" % p, quote(value, safe=""))
                self.assertEqual((sent_verb, url), (verb, path))
                self.assertEqual(kwargs["params"] or {}, {
                    k: "true" if s["type"] == "boolean" else values[k] for k, s in query.items()})
                self.assertEqual(kwargs.get("json") or {}, {k: values[k] for k in body})
        self.assertEqual(self.request.call_count, len(METHODS))
        self.assertEqual(self.client.session.headers["Authorization"], "Apikey k")


TARGETING = {"include": {"and": [{"or": {"urn:li:adTargetingFacet:locations": ["urn:li:geo:103644278"]}}]}}
BUDGET = {"amount": "50", "currencyCode": "USD"}
CAMPAIGN = {
    "name": "Spring posts", "type": "SPONSORED_UPDATES", "objectiveType": "ENGAGEMENT", "costType": "CPM",
    "unitCost": {"amount": "8", "currencyCode": "USD"}, "dailyBudget": BUDGET, "runSchedule": {"start": 1798761600000},
    "locale": {"country": "US", "language": "en"}, "targetingCriteria": TARGETING, "offsiteDeliveryEnabled": False,
    "politicalIntent": "NOT_POLITICAL",
}


class TestRequests(LinkedinAdsCase):
    def test_linkedin_field_names_go_as_they_are_and_the_account_in_the_query(self):
        self.client.create_linkedin_ads_campaign_group("Spring", {"start": 1798761600000}, account_id="512345678",
                                                       idempotency_key="spring-1")
        self.client.create_linkedin_ads_campaign(**CAMPAIGN, campaign_group_id="601", profile_username="my-profile")
        verb, path, kwargs = self.sent(0)
        self.assertEqual((verb, path), ("POST", "/campaign-groups"))
        self.assertEqual(kwargs["params"], {"account_id": "512345678"})
        self.assertEqual(kwargs["json"], {"name": "Spring", "runSchedule": {"start": 1798761600000},
                                          "idempotency_key": "spring-1"})
        verb, path, kwargs = self.sent(1)
        self.assertEqual((verb, path), ("POST", "/campaigns"))
        self.assertEqual(kwargs["params"], {"profile_username": "my-profile"})
        self.assertEqual(kwargs["json"], {**CAMPAIGN, "campaign_group_id": "601"})

    def test_a_campaign_needs_its_schedule(self):
        with self.assertRaises(TypeError):
            self.client.create_linkedin_ads_campaign(**{k: v for k, v in CAMPAIGN.items() if k != "runSchedule"})
        self.request.assert_not_called()

    def test_an_edit_sends_only_what_it_is_given(self):
        self.client.update_linkedin_ads_campaign("701", dailyBudget=BUDGET, name=None)
        self.client.update_linkedin_ads_campaign("701", set={"someNewLinkedinField": 1})
        self.assertEqual(self.sent(0)[:2], ("PATCH", "/campaigns/701"))
        self.assertEqual(self.sent(0)[2]["json"], {"dailyBudget": BUDGET})
        self.assertEqual(self.sent(1)[2]["json"], {"set": {"someNewLinkedinField": 1}})

    def test_null_reaches_the_api_and_removes_the_field(self):
        self.client.update_linkedin_ads_campaign("701", totalBudget=NULL, dailyBudget=BUDGET)
        self.client.update_linkedin_ads_campaign_group("601", set={"totalBudget": None})
        self.client.update_linkedin_ads_creative("801", leadgenCallToAction=NULL)
        self.assertEqual([self.sent(i)[2]["json"] for i in range(3)], [
            {"totalBudget": None, "dailyBudget": BUDGET}, {"set": {"totalBudget": None}}, {"leadgenCallToAction": None}])

    def test_a_boost_for_leads_with_an_automatic_bid_needs_no_unit_cost(self):
        cta = {"destination": "urn:li:adForm:901", "label": "SIGN_UP"}
        self.client.boost_linkedin_ads_post("urn:li:share:1", TARGETING, "NOT_POLITICAL", daily_budget=50,
                                            objective_type="LEAD_GENERATION", optimization_target_type="MAX_LEAD",
                                            leadgen_call_to_action=cta)
        self.assertEqual(self.sent()[2]["json"], {
            "post_urn": "urn:li:share:1", "targeting_criteria": TARGETING, "political_intent": "NOT_POLITICAL",
            "daily_budget": 50, "objective_type": "LEAD_GENERATION", "optimization_target_type": "MAX_LEAD",
            "leadgen_call_to_action": cta})

    def test_boost_keeps_its_targeting(self):
        self.client.boost_linkedin_ads_post("urn:li:share:7300000000000000001", TARGETING, "NOT_POLITICAL", unit_cost=8,
                                            daily_budget=50, offsite_delivery_enabled=True)
        self.assertEqual(self.sent()[:2], ("POST", "/boost"))
        self.assertEqual(self.sent()[2]["json"], {
            "post_urn": "urn:li:share:7300000000000000001", "unit_cost": 8, "targeting_criteria": TARGETING,
            "political_intent": "NOT_POLITICAL", "daily_budget": 50, "offsite_delivery_enabled": True})

    def test_pause_resume_and_archive_need_nothing_but_the_id(self):
        self.client.pause_linkedin_ads_campaign_group("601")
        self.client.resume_linkedin_ads_campaign("701", account_id="512345678")
        self.client.archive_linkedin_ads_creative("801")
        self.assertEqual(self.sent(0)[:2], ("POST", "/campaign-groups/601/pause"))
        self.assertEqual(self.sent(0)[2]["json"], {})
        self.assertEqual(self.sent(1)[:2], ("POST", "/campaigns/701/resume"))
        self.assertEqual(self.sent(1)[2]["params"], {"account_id": "512345678"})
        self.assertEqual(self.sent(2)[:2], ("POST", "/creatives/801/archive"))

    def test_deletes_send_confirm_and_it_is_required(self):
        deletes = [m for m, route in METHODS.items() if route.startswith("DELETE") and m != "disconnect_linkedin_ads_account"]
        self.assertEqual(len(deletes), 4)
        for name in deletes:
            with self.subTest(method=name):
                getattr(self.client, name)("701", confirm=True)
                self.assertEqual(self.sent()[2]["params"], {"confirm": "true"})
                with self.assertRaises(TypeError):
                    getattr(self.client, name)("701")

    def test_leads_and_reports_filter_in_the_query(self):
        self.client.list_linkedin_ads_leads(form_id="901", since="2027-01-01T00:00:00Z", test_leads=False, count=100)
        self.client.get_linkedin_ads_insights(level="creative", ids=["801", "802"], granularity="daily",
                                              metrics=["impressions", "costInLocalCurrency"])
        self.assertEqual(self.sent(0)[:2], ("GET", "/leads"))
        self.assertEqual(self.sent(0)[2]["params"], {"form_id": "901", "since": "2027-01-01T00:00:00Z",
                                                     "test_leads": "false", "count": 100})
        self.assertEqual(self.sent(1)[2]["params"], {"level": "creative", "ids": "801,802", "granularity": "daily",
                                                     "metrics": "impressions,costInLocalCurrency"})

    def test_conversion_events_arrive_whole(self):
        events = [
            {"happened_at": 1798761600000, "email": "ana@example.com", "value": 49.9, "currency": "EUR",
             "event_id": "order-1", "first_name": "Ana", "last_name": "Diaz", "country": "ES"},
            {"happened_at": 1798761600000, "user_ids": [{"idType": "LINKEDIN_FIRST_PARTY_ADS_TRACKING_UUID", "idValue": "u-1"}]},
            {"happened_at": 1798761600000, "sha256_email": "a" * 64, "external_ids": ["crm-7"], "value": 0},
        ]
        self.client.send_linkedin_ads_conversion_events("1001", events, idempotency_key="batch-1")
        self.assertEqual(self.sent()[:2], ("POST", "/conversions/events"))
        self.assertEqual(self.sent()[2]["json"], {"conversion_id": "1001", "events": events, "idempotency_key": "batch-1"})

    def test_an_image_goes_as_a_file_or_by_its_url(self):
        self.client.upload_linkedin_ads_image("1337", file=b"\x89PNG", name="Banner", account_id="512345678")
        self.client.upload_linkedin_ads_image("1337", image_url="https://example.com/a.png")
        kwargs = self.sent(0)[2]
        self.assertEqual(kwargs["files"], [("file", ("file", b"\x89PNG"))])
        self.assertEqual(sorted(kwargs["data"]), [("name", "Banner"), ("organization_id", "1337")])
        self.assertEqual(kwargs["params"], {"account_id": "512345678"})
        self.assertEqual(self.sent(1)[2]["json"], {"organization_id": "1337", "image_url": "https://example.com/a.png"})

    def test_a_write_with_an_unknown_outcome_is_sent_once_and_keeps_its_code_and_details(self):
        response = MagicMock()
        response.status_code = 502
        response.headers = {}
        response.json.return_value = {"success": False, "code": "write_outcome_unknown", "message": "LinkedIn did not confirm the change",
                                      "details": {"created": {"campaign_group_id": "601"}}}
        response.raise_for_status.side_effect = requests.exceptions.HTTPError("502", response=response)
        self.request.return_value = response
        with self.assertRaises(UploadPostError) as ctx:
            self.client.boost_linkedin_ads_post("urn:li:share:1", TARGETING, "NOT_POLITICAL", unit_cost=8, daily_budget=50)
        self.assertEqual((ctx.exception.status_code, ctx.exception.error_code), (502, "write_outcome_unknown"))
        self.assertEqual(ctx.exception.response["details"]["created"], {"campaign_group_id": "601"})
        self.assertEqual(self.request.call_count, 1)


if __name__ == "__main__":
    unittest.main()
