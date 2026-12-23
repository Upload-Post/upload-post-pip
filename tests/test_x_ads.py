"""X Ads (the customer's own X ad account).

There is a method per route of the spec, each one sends every documented field
where the API reads it, the ad account goes as account_id (the API also reads it
from the X-Ads-Account-Id header), deletes send confirm, and a write is never
sent twice. No network: the session is patched.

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

PREFIX = "/uploadposts/ads/x"
BASE = "https://api.upload-post.com/api" + PREFIX
METHODS = {
    "start_x_ads_connection": "POST /connect",
    "list_x_ads_grant_accounts": "GET /grants/{grant_id}/accounts",
    "list_x_ads_accounts": "GET /accounts",
    "connect_x_ads_account": "POST /accounts",
    "disconnect_x_ads_account": "DELETE /accounts/{account_id}",
    "get_x_ads_account": "GET /account",
    "get_x_ads_account_access": "GET /account/access",
    "list_x_ads_funding_instruments": "GET /funding-instruments",
    "list_x_ads_promotable_users": "GET /promotable-users",
    "list_x_ads_campaigns": "GET /campaigns",
    "create_x_ads_campaign": "POST /campaigns",
    "get_x_ads_campaign": "GET /campaigns/{campaign_id}",
    "update_x_ads_campaign": "PATCH /campaigns/{campaign_id}",
    "delete_x_ads_campaign": "DELETE /campaigns/{campaign_id}",
    "pause_x_ads_campaign": "POST /campaigns/{campaign_id}/pause",
    "resume_x_ads_campaign": "POST /campaigns/{campaign_id}/resume",
    "list_x_ads_line_items": "GET /line-items",
    "create_x_ads_line_item": "POST /line-items",
    "get_x_ads_line_item": "GET /line-items/{line_item_id}",
    "update_x_ads_line_item": "PATCH /line-items/{line_item_id}",
    "delete_x_ads_line_item": "DELETE /line-items/{line_item_id}",
    "pause_x_ads_line_item": "POST /line-items/{line_item_id}/pause",
    "resume_x_ads_line_item": "POST /line-items/{line_item_id}/resume",
    "list_x_ads_promoted_posts": "GET /promoted-posts",
    "create_x_ads_promoted_posts": "POST /promoted-posts",
    "delete_x_ads_promoted_post": "DELETE /promoted-posts/{promoted_post_id}",
    "list_x_ads_posts": "GET /posts",
    "create_x_ads_post": "POST /posts",
    "boost_x_post": "POST /boost",
    "list_x_ads_targeting": "GET /targeting",
    "add_x_ads_targeting": "POST /targeting",
    "delete_x_ads_targeting": "DELETE /targeting/{targeting_id}",
    "list_x_ads_targeting_options": "GET /targeting/options/{kind}",
    "get_x_ads_insights": "GET /insights",
    "list_x_ads_audiences": "GET /audiences",
    "create_x_ads_audience": "POST /audiences",
    "get_x_ads_audience": "GET /audiences/{audience_id}",
    "delete_x_ads_audience": "DELETE /audiences/{audience_id}",
    "update_x_ads_audience_users": "POST /audiences/{audience_id}/users",
    "list_x_ads_lead_forms": "GET /lead-forms",
    "get_x_ads_lead_form": "GET /lead-forms/{lead_form_id}",
}

with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "codegen", "openapi.json"),
          encoding="utf-8") as _fh:
    SPEC = json.load(_fh)


def resolve(node):
    while isinstance(node, dict) and "$ref" in node:
        target = SPEC
        for part in node["$ref"][2:].split("/"):
            target = target[part]
        node = target
    return node or {}


def spec_routes():
    """'VERB /path' -> query fields, body fields and required body fields of every
    X Ads route. {action} counts as one route per value (pause, resume)."""
    routes = {}
    for path, item in SPEC["paths"].items():
        if not path.startswith(PREFIX + "/"):
            continue
        for verb, op in item.items():
            params = [resolve(p) for p in op.get("parameters", [])]
            schema = resolve(op.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema"))
            fields = ({p["name"]: resolve(p["schema"]) for p in params if p["in"] == "query"},
                      {k: resolve(v) for k, v in schema.get("properties", {}).items()}, schema.get("required", []))
            actions = next((p["schema"]["enum"] for p in params if p["name"] == "action"), [""])
            for action in actions:
                routes[f"{verb.upper()} {path[len(PREFIX):].replace('{action}', action)}"] = fields
    return routes


ROUTES = spec_routes()


def sample(name, schema):
    if schema.get("enum"):
        return schema["enum"][0]
    if schema["type"] == "integer":
        return 5500000
    if schema["type"] == "boolean":
        return True
    if schema["type"] == "array":
        return [{"some_key": "v"}] if resolve(schema["items"])["type"] == "object" else ["v1", "v2"]
    return f"v_{name}"


class XAdsCase(unittest.TestCase):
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


class TestCoversTheSpec(XAdsCase):
    def test_every_route_has_its_method_and_no_method_is_left_without_a_route(self):
        self.assertEqual(sorted(METHODS.values()), sorted(ROUTES))
        self.assertEqual(len(METHODS), 41)
        table = [f"{verb} {route[len(PREFIX):]}" for verb, route, _ in UploadPostClient._OPENAPI_OPERATIONS.values()
                 if route.startswith(PREFIX + "/")]
        self.assertEqual(sorted(table), sorted(METHODS.values()))
        for name in METHODS:
            self.assertTrue(callable(getattr(UploadPostClient, name, None)), name)
            self.assertNotIn("Not generally available", getattr(UploadPostClient, name).__doc__, name)
        extra = [n for n in dir(UploadPostClient) if re.search(r"_x_(ads|post)", n) and n not in METHODS]
        self.assertEqual(extra, [])

    def test_every_method_sends_every_field(self):
        for name, route in METHODS.items():
            with self.subTest(method=name):
                verb, path = route.split(" ")
                query, body, required = ROUTES[route]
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
                if verb == "DELETE" and body:
                    self.assertEqual(required, ["confirm"])
        self.assertEqual(self.request.call_count, len(METHODS))
        self.assertEqual(self.client.session.headers["Authorization"], "Apikey k")


class TestRequests(XAdsCase):
    def test_campaign_and_line_item_with_the_account_in_the_query_and_money_in_micros(self):
        self.client.create_x_ads_campaign("Spring sale", account_id="18ce54abc1d",
                                          total_budget_amount_local_micro=100000000, idempotency_key="spring-1")
        self.client.create_x_ads_line_item(
            campaign_id="hx7k2", objective="ENGAGEMENTS", product_type="PROMOTED_TWEETS", placements=["ALL_ON_TWITTER"],
            daily_budget_amount_local_micro=10000000, start_time="2027-01-01T00:00:00Z", end_time="2027-01-08T00:00:00Z",
            profile_username="my-profile")
        verb, path, kwargs = self.sent(0)
        self.assertEqual((verb, path), ("POST", "/campaigns"))
        self.assertEqual(kwargs["params"], {"account_id": "18ce54abc1d"})
        self.assertEqual(kwargs["json"], {"name": "Spring sale", "total_budget_amount_local_micro": 100000000,
                                          "idempotency_key": "spring-1"})
        verb, path, kwargs = self.sent(1)
        self.assertEqual((verb, path), ("POST", "/line-items"))
        self.assertEqual(kwargs["params"], {"profile_username": "my-profile"})
        self.assertEqual(kwargs["json"], {
            "campaign_id": "hx7k2", "objective": "ENGAGEMENTS", "product_type": "PROMOTED_TWEETS",
            "placements": ["ALL_ON_TWITTER"], "daily_budget_amount_local_micro": 10000000,
            "start_time": "2027-01-01T00:00:00Z", "end_time": "2027-01-08T00:00:00Z"})

    def test_a_line_item_needs_its_daily_budget(self):
        with self.assertRaises(TypeError):
            self.client.create_x_ads_line_item(campaign_id="hx7k2", objective="ENGAGEMENTS", product_type="PROMOTED_TWEETS",
                                               placements=["ALL_ON_TWITTER"], start_time="2027-01-01T00:00:00Z",
                                               end_time="2027-01-08T00:00:00Z")
        self.request.assert_not_called()

    def test_boost_and_targeting_keep_their_criteria_and_a_post_id_stays_a_string(self):
        criteria = [{"targeting_type": "LANGUAGE", "targeting_value": "en"},
                    {"targeting_type": "UNORDERED_KEYWORD", "targeting_value": "casino", "operator_type": "NE"}]
        self.client.boost_x_post(10000000, "2027-01-08T00:00:00Z", post_id="1990000000000000001", targeting=criteria)
        self.client.add_x_ads_targeting("m4p9z", criteria=criteria)
        self.assertEqual(self.sent(0)[2]["json"]["post_id"], "1990000000000000001")
        self.assertEqual(self.sent(0)[2]["json"]["targeting"], criteria)
        self.assertEqual(self.sent(1)[2]["json"], {"line_item_id": "m4p9z", "criteria": criteria})

    def test_null_empties_a_field_and_none_is_not_sent(self):
        self.client.update_x_ads_line_item("m4p9z", total_budget_amount_local_micro=NULL, name=None)
        verb, path, kwargs = self.sent()
        self.assertEqual((verb, path), ("PATCH", "/line-items/m4p9z"))
        self.assertEqual(kwargs["json"], {"total_budget_amount_local_micro": None})
        self.client.update_x_ads_campaign("hx7k2", total_budget_amount_local_micro=None, name="New name")
        self.assertEqual(self.sent()[2]["json"], {"name": "New name"})

    def test_pause_and_resume_need_nothing_but_the_id(self):
        self.client.pause_x_ads_campaign("hx7k2")
        self.client.resume_x_ads_line_item("m4p9z", account_id="18ce54abc1d", idempotency_key="go-1")
        self.assertEqual(self.sent(0)[:2], ("POST", "/campaigns/hx7k2/pause"))
        self.assertEqual(self.sent(0)[2]["json"], {})
        self.assertEqual(self.sent(1)[:2], ("POST", "/line-items/m4p9z/resume"))
        self.assertEqual((self.sent(1)[2]["params"], self.sent(1)[2]["json"]),
                         ({"account_id": "18ce54abc1d"}, {"idempotency_key": "go-1"}))

    def test_deletes_send_confirm_and_it_is_required(self):
        for name in [m for m, route in METHODS.items() if route.startswith("DELETE") and m != "disconnect_x_ads_account"]:
            with self.subTest(method=name):
                getattr(self.client, name)("x1", confirm=True)
                self.assertEqual(self.sent()[2]["json"], {"confirm": True})
                with self.assertRaises(TypeError):
                    getattr(self.client, name)("x1")

    def test_lists_of_ids_go_comma_separated_in_the_query(self):
        self.client.get_x_ads_insights(entity="LINE_ITEM", entity_ids=["m4p9z", "m4p9y"], granularity="DAY",
                                       start="2027-01-01", end="2027-01-03")
        self.client.list_x_ads_targeting_options("locations", q="Madrid", location_type="CITIES")
        self.assertEqual(self.sent(0)[2]["params"], {"entity": "LINE_ITEM", "entity_ids": "m4p9z,m4p9y",
                                                     "granularity": "DAY", "start": "2027-01-01", "end": "2027-01-03"})
        self.assertEqual(self.sent(1)[1], "/targeting/options/locations")
        self.assertEqual(self.sent(1)[2]["params"], {"q": "Madrid", "location_type": "CITIES"})

    def test_a_write_with_an_unknown_outcome_is_sent_once_and_keeps_its_code_and_details(self):
        response = MagicMock()
        response.status_code = 502
        response.headers = {}
        response.json.return_value = {"success": False, "code": "write_outcome_unknown", "message": "X did not confirm the change",
                                      "details": {"created": {"campaign_id": "hx7k2"}}}
        response.raise_for_status.side_effect = requests.exceptions.HTTPError("502", response=response)
        self.request.return_value = response
        with self.assertRaises(UploadPostError) as ctx:
            self.client.boost_x_post(10000000, "2027-01-08T00:00:00Z", post_id="1")
        self.assertEqual((ctx.exception.status_code, ctx.exception.error_code), (502, "write_outcome_unknown"))
        self.assertEqual(ctx.exception.response["details"]["created"], {"campaign_id": "hx7k2"})
        self.assertEqual(self.request.call_count, 1)


if __name__ == "__main__":
    unittest.main()
