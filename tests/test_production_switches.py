"""The client offers only what is switched on in production.

Features that are built but off there (codegen/sdk-map.json "excluded",
test_upload_fields NOT_SENT) must not reach the client: customers ask for them
and they cannot be turned on for them. The ones switched on on 2026-11-25 (and
the Threads permissions Meta approved, on 2026-12-18, and Instagram music on
Reels) are sent here.

Run with: python -m unittest discover -s tests
"""

import json
import os
import re
import unittest
from unittest.mock import MagicMock, patch

from upload_post import UploadPostClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "codegen", "sdk-map.json"), encoding="utf-8") as fh:
    MAP = json.load(fh)
SHIPPED = ""
for name in ("upload_post/api_client.py", "README.md"):
    with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
        SHIPPED += fh.read()

OFF_MARKERS = [
    "/ads/meta", "spark/authorize-post", "tiktok_spark_scope_missing", "authorization_days", "Spark Ads permission", "instagram_mention_received", "message_reactions", "messaging_seen", "messaging_referral", "instagram_connection",
    "ads/linkedin/audiences", "linkedin_ads_audience_members", "atched audience", "linkedin_ads_disabled",
    "linkedin/reactions", "member-analytics", "tiktok/mentions", "ad-authorization",
    "visitor-posts", "whatsapp/flows", "participant_ids", "include_users",
    "facebook_tags", "| /catalogs", "terms/related", "trends/keywords",
]

SWITCHED_ON = [
    "getFacebookInsights", "listFacebookPageRatings", "listFacebookPageTaggedPosts", "listFacebookVideoCaptions",
    "updateFacebookVideoCaptions", "readPinterestApi", "postPinterestApi", "patchPinterestApi", "deletePinterestApi",
    "listThreadsGhostPosts", "listInstagramStories", "listInstagramTaggedMedia", "editWhatsappTemplate",
    "listWhatsappBlockedUsers", "blockWhatsappUsers", "unblockWhatsappUsers", "getWhatsappAutomation",
    "setWhatsappAutomation", "getWhatsappNumber", "updateWhatsappNumber", "getWhatsappAnalytics",
    "enableWhatsappTemplateInsights", "listWhatsappTemplateLibrary", "getInstagramMessagingProfile",
    "setInstagramMessagingProfile", "deleteInstagramMessagingProfile", "getXMentions", "readX", "manageXLists",
]

# Switched on on 2026-12-18 (Meta approved the Threads permissions):
# operationId -> (call, HTTP method, path ending, query params sent).
THREADS_ON = {
    "searchThreadsLocations": (lambda c: c.search_threads_locations("u", q="Madrid"), "GET",
                               "/uploadposts/threads/locations", {"user": "u", "q": "Madrid"}),
    "getThreadsLocation": (lambda c: c.get_threads_location("123", "u"), "GET",
                           "/uploadposts/threads/locations/123", {"user": "u"}),
    "listThreadsMentions": (lambda c: c.list_threads_mentions("u", limit=10), "GET",
                            "/uploadposts/threads/mentions", {"user": "u", "limit": 10}),
    "searchThreadsPosts": (lambda c: c.search_threads_posts("u", "cats", search_type="RECENT", search_mode="TAG"),
                           "GET", "/uploadposts/threads/search",
                           {"user": "u", "q": "cats", "search_type": "RECENT", "search_mode": "TAG"}),
    "listThreadsRecentSearches": (lambda c: c.list_threads_recent_searches("u"), "GET",
                                  "/uploadposts/threads/search/recent", {"user": "u"}),
    "lookupThreadsProfile": (lambda c: c.lookup_threads_profile("threads", "u"), "GET",
                             "/uploadposts/threads/profiles/threads", {"user": "u"}),
    "listThreadsProfilePosts": (lambda c: c.list_threads_profile_posts("threads", "u", limit=5), "GET",
                                "/uploadposts/threads/profiles/threads/posts", {"user": "u", "limit": 5}),
    "getThreadsGeoGatingEligibility": (lambda c: c.get_threads_geo_gating_eligibility("u"), "GET",
                                       "/uploadposts/threads/geo-gating", {"user": "u"}),
    "listThreadsPendingReplies": (lambda c: c.list_threads_pending_replies("u", "1789", approval_status="pending"),
                                  "GET", "/uploadposts/threads/pending-replies",
                                  {"user": "u", "post_id": "1789", "approval_status": "pending"}),
}


def snake(name):
    for a, b in (("LinkedIn", "Linkedin"), ("OAuth", "Oauth")):
        name = name.replace(a, b)
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower()


class TestOffIsNotInTheClient(unittest.TestCase):
    def test_no_method_for_an_excluded_operation(self):
        for op_id in MAP["excluded"]:
            with self.subTest(operation=op_id):
                self.assertNotIn(op_id, UploadPostClient._OPENAPI_OPERATIONS)
                self.assertFalse(hasattr(UploadPostClient, snake(op_id)))

    def test_no_mention_of_what_is_off(self):
        for marker in OFF_MARKERS:
            with self.subTest(marker=marker):
                self.assertNotIn(marker, SHIPPED)


class MockedClient(unittest.TestCase):
    """A client whose requests never reach the real API."""

    def setUp(self):
        self.client = UploadPostClient("k")
        response = MagicMock()
        response.json.return_value = {"success": True}
        response.raise_for_status.return_value = None
        self.post = patch.object(self.client.session, "post", return_value=response).start()
        self.get = patch.object(self.client.session, "get", return_value=response).start()
        # Generated methods go through session.request: never reach the real API.
        self.request = patch.object(self.client.session, "request", return_value=response).start()
        self.addCleanup(patch.stopall)

    def form(self):
        out = {}
        for key, value in self.post.call_args[1].get("data") or []:
            out.setdefault(key, []).append(value)
        return out


class TestSwitchedOn(MockedClient):
    def test_generated_methods(self):
        for op_id in SWITCHED_ON:
            with self.subTest(operation=op_id):
                self.assertTrue(callable(getattr(self.client, snake(op_id))))
                self.assertFalse(UploadPostClient._OPENAPI_OPERATIONS[op_id][2].get("na"))

    def test_threads_text_post(self):
        self.client.upload_text(title="t", user="u", platforms=["threads"], threads_gif_id="g1",
                                threads_text_spoilers=[{"offset": 0, "length": 4}], threads_ghost_post=True)
        f = self.form()
        self.assertEqual(f["threads_gif_id"], ["g1"])
        self.assertEqual(f["threads_text_spoilers"], ['[{"offset": 0, "length": 4}]'])
        self.assertEqual(f["threads_ghost_post"], ["true"])

    def test_threads_spoiler_media(self):
        self.client.upload_photos(["https://example.com/a.jpg"], title="t", user="u", platforms=["threads"],
                                  threads_spoiler_media=True)
        self.assertEqual(self.form()["threads_spoiler_media"], ["true"])

    def test_facebook_backdating(self):
        self.client.upload_text(title="t", user="u", platforms=["facebook"], facebook_backdated_time="2024-01-02",
                                facebook_backdated_time_granularity="day")
        f = self.form()
        self.assertEqual(f["facebook_backdated_time"], ["2024-01-02"])
        self.assertEqual(f["facebook_backdated_time_granularity"], ["day"])

    def test_x_video_card_and_clip(self):
        self.client.upload_video("https://example.com/v.mp4", title="t", user="u", platforms=["x"],
                                 x_video_title="T", x_video_cta="visit_site", x_video_cta_url="https://example.com")
        f = self.form()
        self.assertEqual(f["x_video_title"], ["T"])
        self.assertEqual(f["x_video_cta"], ["visit_site"])
        self.client.upload_text(title="t", user="u", platforms=["x"], x_clip_post_id="9", x_clip_start_seconds=10,
                                x_clip_end_seconds=30)
        f = self.form()
        self.assertEqual(f["x_clip_post_id"], ["9"])
        self.assertEqual(f["x_clip_start_seconds"], ["10"])

    def test_instagram_video_through_upload_photos(self):
        self.client.upload_photos(["https://example.com/v.mp4"], title="t", user="u", platforms=["instagram"],
                                  cover_url="https://example.com/c.jpg", thumb_offset=1500, share_to_feed=False,
                                  audio_name="Song")
        f = self.form()
        self.assertEqual(f["cover_url"], ["https://example.com/c.jpg"])
        self.assertEqual(f["thumb_offset"], ["1500"])
        self.assertEqual(f["share_to_feed"], ["false"])
        self.assertEqual(f["audio_name"], ["Song"])

    def test_create_comment_image_url(self):
        self.client.create_comment(user="u", platform="tiktok", message="hi", post_id="1",
                                   image_url="https://example.com/a.jpg")
        self.assertEqual(self.post.call_args[1]["json"]["image_url"], "https://example.com/a.jpg")

    def test_suggestions_trending(self):
        self.client.get_suggestions(user="u", platform="tiktok", type="trending", personalized=True)
        params = self.get.call_args[1]["params"]
        self.assertEqual(params["type"], "trending")
        self.assertEqual(params["personalized"], "true")

    def test_send_dm_whatsapp_extras(self):
        self.client.send_dm(user="u", platform="whatsapp", recipient_id="34600000000", message="Hi",
                            flow={"flow_id": "f1", "cta": "Open"}, location_request=True,
                            carousel=[{"media_url": "https://example.com/a.jpg", "media_type": "image"}],
                            call_button={"display_text": "Call"})
        body = self.post.call_args[1]["json"]
        self.assertEqual(body["flow"], {"flow_id": "f1", "cta": "Open"})
        self.assertIs(body["location_request"], True)
        self.assertEqual(len(body["carousel"]), 1)
        self.assertEqual(body["call_button"], {"display_text": "Call"})

    def test_read_x(self):
        self.client.read_x("search_recent", "u", query="upload")
        args, kwargs = self.request.call_args
        self.assertEqual(args[0], "GET")
        self.assertTrue(args[1].endswith("/uploadposts/x/read/search_recent"))
        self.assertEqual(kwargs["params"]["query"], "upload")

    def test_instagram_top_level_comment(self):
        self.client.create_comment(user="u", platform="instagram", message="hi", post_id="1789")
        body = self.post.call_args[1]["json"]
        self.assertEqual(body["post_id"], "1789")
        self.assertNotIn("comment_id", body)

    def test_instagram_messaging_profile(self):
        self.client.set_instagram_messaging_profile(user="u", ice_breakers=[{"question": "Hours?", "payload": "HOURS"}])
        args, kwargs = self.request.call_args
        self.assertEqual(args[0], "POST")
        self.assertTrue(args[1].endswith("/uploadposts/dms/instagram/profile"))
        self.assertEqual(kwargs["json"]["ice_breakers"], [{"question": "Hours?", "payload": "HOURS"}])
        self.client.delete_instagram_messaging_profile(user="u", fields=["persistent_menu"], confirm=True)
        self.assertEqual(self.request.call_args[0][0], "DELETE")
        self.client.get_instagram_messaging_profile(user="u")
        self.assertEqual(self.request.call_args[0][0], "GET")

    def test_read_x_reposts_of_me(self):
        self.client.read_x("reposts_of_me", "u")
        self.assertTrue(self.request.call_args[0][1].endswith("/uploadposts/x/read/reposts_of_me"))


class TestThreadsSwitchedOn(MockedClient):
    """Threads permissions Meta approved, switched on on 2026-12-18."""

    def test_generated_threads_methods(self):
        for op_id, (call, method, path, params) in THREADS_ON.items():
            with self.subTest(operation=op_id):
                self.assertNotIn(op_id, MAP["excluded"])
                self.assertFalse(UploadPostClient._OPENAPI_OPERATIONS[op_id][2].get("na"))
                call(self.client)
                args, kwargs = self.request.call_args
                self.assertEqual(args[0], method)
                self.assertTrue(args[1].endswith(path), args[1])
                for key, value in params.items():
                    self.assertEqual(str(kwargs["params"][key]), str(value), key)

    def test_threads_upload_fields(self):
        self.client.upload_text(title="t", user="u", platforms=["threads"], threads_location_id="123",
                                threads_share_to_instagram=True, threads_share_to_instagram_dark_mode=True,
                                threads_enable_reply_approvals=True, threads_allowlisted_country_codes=["US", "CA"])
        f = self.form()
        self.assertEqual(f["threads_location_id"], ["123"])
        self.assertEqual(f["threads_share_to_instagram"], ["true"])
        self.assertEqual(f["threads_share_to_instagram_dark_mode"], ["true"])
        self.assertEqual(f["threads_enable_reply_approvals"], ["true"])
        self.assertEqual(f["threads_allowlisted_country_codes"], ["US,CA"])
        self.client.upload_photos(["https://example.com/a.jpg"], title="t", user="u", platforms=["threads"],
                                  threads_location_id="9", threads_allowlisted_country_codes="US,MX")
        f = self.form()
        self.assertEqual(f["threads_location_id"], ["9"])
        self.assertEqual(f["threads_allowlisted_country_codes"], ["US,MX"])
        self.client.upload_video("https://example.com/v.mp4", title="t", user="u", platforms=["threads"],
                                 threads_share_to_instagram=False)
        self.assertEqual(self.form()["threads_share_to_instagram"], ["false"])

    def test_threads_post_and_reply_can_be_deleted(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            self.client.unpublish_post("u", "threads", "1789")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/posts/unpublish", "POST"))
            self.assertEqual(req.call_args[1]["json_data"], {"user": "u", "platform": "threads", "post_id": "1789"})
            self.client.delete_comment(user="u", platform="threads", comment_id="1790")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/comments/delete", "DELETE"))
            self.assertEqual(req.call_args[1]["json_data"], {"platform": "threads", "user": "u", "comment_id": "1790"})

    def test_threads_pending_reply_approve_and_ignore(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            for action in ("approve", "ignore"):
                self.client.comment_action(user="u", platform="threads", comment_id="1790", action=action)
                self.assertEqual(req.call_args[0][:2], ("/uploadposts/comments/action", "POST"))
                self.assertEqual(req.call_args[1]["json_data"],
                                 {"platform": "threads", "user": "u", "comment_id": "1790", "action": action})


class TestInstagramMusic(MockedClient):
    def test_search_instagram_audio(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            self.client.search_instagram_audio("my-profile")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/audio", "GET"))
            self.assertEqual(req.call_args[1]["params"], {"profile": "my-profile"})
            self.client.search_instagram_audio("my-profile", audio_type="original_sound", q="summer vibes")
            self.assertEqual(req.call_args[1]["params"],
                             {"profile": "my-profile", "audio_type": "original_sound", "q": "summer vibes"})
            self.client.search_instagram_audio("my-profile", audio_id=1234567890123456)
            self.assertEqual(req.call_args[1]["params"], {"profile": "my-profile", "audio_id": "1234567890123456"})

    def test_upload_video_sends_audio_fields(self):
        self.client.upload_video("https://example.com/v.mp4", title="t", user="u", platforms=["instagram"],
                                 media_type="REELS", instagram_audio_id="1234567890123456",
                                 instagram_audio_volume=80, instagram_video_volume=20)
        f = self.form()
        self.assertEqual(f["instagram_audio_id"], ["1234567890123456"])
        self.assertEqual(f["instagram_audio_volume"], ["80"])
        self.assertEqual(f["instagram_video_volume"], ["20"])

    def test_no_audio_fields_when_not_set(self):
        self.client.upload_video("https://example.com/v.mp4", title="t", user="u", platforms=["instagram"])
        f = self.form()
        for key in ("instagram_audio_id", "instagram_audio_volume", "instagram_video_volume"):
            self.assertNotIn(key, f)


class TestInstagramNewerConnection(MockedClient):
    """Polls, comment prompts, paid partnership and reads, switched on 2026-12-20."""

    NEW_FIELDS = ("instagram_poll", "instagram_poll_extended", "instagram_comment_prompt",
                  "instagram_paid_partnership", "instagram_sponsor_ids")

    def test_upload_video_sends_poll_and_paid_partnership(self):
        self.client.upload_video("https://example.com/v.mp4", title="t", user="u", platforms=["instagram"],
                                 instagram_poll=["Yes", "No"], instagram_poll_extended=True,
                                 instagram_paid_partnership=True,
                                 instagram_sponsor_ids=["17841400000000001", "17841400000000002"])
        f = self.form()
        self.assertEqual(f["instagram_poll"], ['["Yes", "No"]'])
        self.assertEqual(f["instagram_poll_extended"], ["true"])
        self.assertEqual(f["instagram_paid_partnership"], ["true"])
        self.assertEqual(f["instagram_sponsor_ids"], ['["17841400000000001", "17841400000000002"]'])
        self.assertNotIn("instagram_comment_prompt", f)

    def test_upload_photos_sends_comment_prompt_and_poll_object(self):
        self.client.upload_photos(["https://example.com/a.jpg"], title="t", user="u", platforms=["instagram"],
                                  instagram_comment_prompt=True, instagram_sponsor_ids="178414,178415")
        f = self.form()
        self.assertEqual(f["instagram_comment_prompt"], ["true"])
        self.assertEqual(f["instagram_sponsor_ids"], ["178414,178415"])
        self.assertNotIn("instagram_poll", f)
        self.client.upload_photos(["https://example.com/a.jpg"], title="t", user="u", platforms=["instagram"],
                                  instagram_poll={"option_a": "A", "option_b": "B"})
        self.assertEqual(self.form()["instagram_poll"], ['{"option_a": "A", "option_b": "B"}'])

    def test_no_new_fields_when_not_set(self):
        self.client.upload_photos(["https://example.com/a.jpg"], title="t", user="u", platforms=["instagram"])
        f = self.form()
        for key in self.NEW_FIELDS:
            self.assertNotIn(key, f)

    def test_business_discovery(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            self.client.get_instagram_business_discovery("p", "brand", media_limit=0, after="c1")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/business-discovery", "GET"))
            self.assertEqual(req.call_args[1]["params"],
                             {"profile": "p", "username": "brand", "media_limit": 0, "after": "c1"})
            self.client.get_instagram_business_discovery("p", "brand")
            self.assertEqual(req.call_args[1]["params"], {"profile": "p", "username": "brand"})

    def test_collaboration_invites(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            self.client.list_instagram_collaboration_invites("p", limit=10)
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/collaboration-invites", "GET"))
            self.assertEqual(req.call_args[1]["params"], {"profile": "p", "limit": 10})
            for accept in (True, False):
                self.client.answer_instagram_collaboration_invite("p", 1790, accept)
                self.assertEqual(req.call_args[0][:2],
                                 ("/uploadposts/instagram/collaboration-invites?profile=p", "POST"))
                self.assertEqual(req.call_args[1]["json_data"], {"profile": "p", "media_id": "1790", "accept": accept})

    def test_collaborative_media(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            self.client.list_instagram_collaborative_media("p", media_id=1790, after="c")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/collaborative-media", "GET"))
            self.assertEqual(req.call_args[1]["params"], {"profile": "p", "after": "c", "media_id": "1790"})

    def test_poll_prompt_and_copyright_of_one_post(self):
        with patch.object(self.client, "_request", return_value={"success": True}) as req:
            self.client.get_instagram_poll_results("p", "1790")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/media/1790/poll", "GET"))
            self.assertEqual(req.call_args[1]["params"], {"profile": "p"})
            self.client.list_instagram_prompt_responses("p", "1790", limit=25, after="x")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/media/1790/prompt-responses", "GET"))
            self.assertEqual(req.call_args[1]["params"], {"profile": "p", "limit": 25, "after": "x"})
            self.client.get_instagram_copyright_check("p", "1790")
            self.assertEqual(req.call_args[0][:2], ("/uploadposts/instagram/media/1790/copyright", "GET"))
            self.assertEqual(req.call_args[1]["params"], {"profile": "p"})


if __name__ == "__main__":
    unittest.main()
