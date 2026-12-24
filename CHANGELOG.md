# Changelog

## 2.33.0

LinkedIn Ads: run ads on your own LinkedIn ad account (LinkedIn charges the spend;
Upload-Post never does). Only additions: no existing method changes its name,
arguments or result.

### Added

- 57 methods under "LinkedIn Ads":
  - Connection and account: `start_linkedin_ads_connection`,
    `list_linkedin_ads_grant_accounts`, `connect_linkedin_ads_account`,
    `list_linkedin_ads_accounts`, `disconnect_linkedin_ads_account`,
    `get_linkedin_ads_account`, `update_linkedin_ads_account`,
    `list_linkedin_ads_account_users`, `set_linkedin_ads_account_user`,
    `remove_linkedin_ads_account_user`.
  - Boost a post of a Page in one call: `boost_linkedin_ads_post`.
  - Campaign groups, campaigns and creatives: `list_`, `get_`, `create_`, `update_`,
    `pause_`, `resume_`, `archive_`, `delete_` and `get_..._insights` of
    `linkedin_ads_campaign_group`, `linkedin_ads_campaign` and `linkedin_ads_creative`.
  - Targeting and bids: `list_linkedin_ads_targeting_facets`,
    `search_linkedin_ads_targeting_entities`, `count_linkedin_ads_audience`,
    `get_linkedin_ads_budget_pricing`.
  - Pages, posts and images: `list_linkedin_ads_pages`, `list_linkedin_ads_page_posts`,
    `create_linkedin_ads_post`, `upload_linkedin_ads_image` (a `file` or `image_url`).
  - Metrics: `get_linkedin_ads_insights`.
  - Lead forms and leads: `list_linkedin_ads_lead_forms`, `get_linkedin_ads_lead_form`,
    `create_linkedin_ads_lead_form`, `update_linkedin_ads_lead_form`,
    `list_linkedin_ads_leads`.
  - Conversions: `list_linkedin_ads_conversions`, `create_linkedin_ads_conversion`,
    `update_linkedin_ads_conversion`, `associate_linkedin_ads_conversion`,
    `send_linkedin_ads_conversion_events`.
- LinkedIn Ads has its own sign-in: connecting or disconnecting it never touches the
  LinkedIn connection used to publish.
- Everything is created as a draft unless you send another status. Campaign groups,
  campaigns, creatives, lead forms and conversions take LinkedIn's own field names
  (`runSchedule`, `targetingCriteria`...) and the SDK sends them as they are.
- The ad account is chosen per call with `account_id` or `profile_username`.
- Deletes need `confirm=True`. No write is retried: `write_outcome_unknown` means
  that LinkedIn did not confirm the change, so check Campaign Manager before
  repeating it.
- README section "LinkedIn Ads".
- codegen/openapi.json gets only the LinkedIn Ads paths, their tag and their
  components. codegen/generate.py reads "extra_fields" of sdk-map.json: body fields
  the API takes and the spec does not list yet.

## 2.32.0

X Ads: run ads on your own X (Twitter) ad account (X charges the spend;
Upload-Post never does). Only additions: no existing method changes its name,
arguments or result.

### Added

- 41 methods under "X Ads":
  - Connection and account: `start_x_ads_connection`, `list_x_ads_grant_accounts`,
    `connect_x_ads_account`, `list_x_ads_accounts`, `disconnect_x_ads_account`,
    `get_x_ads_account`, `get_x_ads_account_access`, `list_x_ads_funding_instruments`,
    `list_x_ads_promotable_users`.
  - Boost a post that is already on X in one call: `boost_x_post`.
  - Campaigns and line items: `list_`, `get_`, `create_`, `update_`, `pause_`,
    `resume_` and `delete_` of `x_ads_campaign` and `x_ads_line_item`.
  - Targeting: `list_x_ads_targeting`, `add_x_ads_targeting`,
    `delete_x_ads_targeting`, `list_x_ads_targeting_options`.
  - Posts: `list_x_ads_posts`, `create_x_ads_post`, `list_x_ads_promoted_posts`,
    `create_x_ads_promoted_posts`, `delete_x_ads_promoted_post`.
  - Metrics: `get_x_ads_insights`.
  - Custom audiences and lead forms: `list_x_ads_audiences`, `get_x_ads_audience`,
    `create_x_ads_audience`, `update_x_ads_audience_users`, `delete_x_ads_audience`,
    `list_x_ads_lead_forms`, `get_x_ads_lead_form`.
- Everything is created paused unless you send `status`. The daily budget goes on
  each line item, where it is required; a campaign only takes an optional total cap.
  Money is in micros and ids are strings.
- The ad account is chosen per call with `account_id` (sent as the `account_id` query
  parameter, which the API reads like the `X-Ads-Account-Id` header) or `profile_username`.
- Deletes need `confirm=True`. No write is retried: `write_outcome_unknown` means that
  X did not confirm the change, so check X Ads Manager before repeating it.
- `upload_post.NULL`: sends an explicit JSON null in the body of the generated
  methods, for the fields the API empties with it (the total budget of a campaign or
  a line item, for example). `None` is still not sent.
- README section "X Ads".
- codegen/openapi.json gets only the X Ads paths, their tag and their components;
  nothing else of the newer spec. codegen/generate.py can split an operation whose
  path ends in a choice (`/{action}`) into one method per value.

## 2.31.0

### Added

- Instagram fields on `upload_video()` and `upload_photos()`: `instagram_poll`
  (2-4 options of 1-25 characters, as a list or `{"option_a".."option_d"}`; the
  caption is the question), `instagram_poll_extended`, `instagram_comment_prompt`
  (the caption becomes a prompt answered in the comments),
  `instagram_paid_partnership` ("Paid partnership" label) and
  `instagram_sponsor_ids` (up to 2 brands). Polls and prompts: one per post, feed
  photos, carousels and Reels, not Stories.
- Instagram methods: `get_instagram_business_discovery(profile, username,
  media_limit=None, after=None)`, `list_instagram_collaboration_invites(profile,
  limit=None, after=None)`, `answer_instagram_collaboration_invite(profile,
  media_id, accept)`, `list_instagram_collaborative_media(profile, media_id=None,
  limit=None, after=None)`, `get_instagram_poll_results(profile, media_id)`,
  `list_instagram_prompt_responses(profile, media_id, limit=None, after=None)`
  and `get_instagram_copyright_check(profile, media_id)` (videos and Reels; a
  photo answers `instagram_copyright_video_only`).
- All of them need the newer Instagram connection; an account connected before it
  answers `instagram_reconnect_required` with `connect_url`: reconnect Instagram
  once. Instagram post analytics of these accounts also carry extra counters
  (`shares_count`, `saved_count`, `reposts_count`, `total_like_count`,
  `total_comments_count`, `total_views_count`).

## 2.30.0

### Added

- Instagram music on Reels: `search_instagram_audio(profile, audio_type=None,
  q=None, audio_id=None)` searches licensed music (`audio_type="music"`, the
  default) or original sounds (`"original_sound"`); without `q` it returns what
  is trending, with `audio_id` that audio's details.
- `upload_video()` fields for Instagram Reels: `instagram_audio_id` (the
  `audio_id` of a search result), `instagram_audio_volume` and
  `instagram_video_volume` (1-100). Reels only. They need the current Instagram
  connection (`audio` in the Instagram account's `capabilities`); an account
  connected before it answers `instagram_reconnect_required` with
  `connect_url`: open it (or send a new connection link for the profile) to
  reconnect Instagram once.

## 2.29.0

### Added

- Threads (Meta approved the permissions): `search_threads_locations`,
  `get_threads_location`, `list_threads_mentions`, `search_threads_posts`
  (keyword or topic tag), `list_threads_recent_searches`,
  `lookup_threads_profile`, `list_threads_profile_posts`,
  `get_threads_geo_gating_eligibility` and `list_threads_pending_replies`.
- Threads upload fields on `upload_video`, `upload_photos` and `upload_text`:
  `threads_location_id` (tag a place), `threads_share_to_instagram` and
  `threads_share_to_instagram_dark_mode` (also share to the Instagram Story),
  `threads_enable_reply_approvals` (replies wait for approval) and
  `threads_allowlisted_country_codes` (geo-gating; a list or `"US,CA"`).
- `comment_action()` takes `approve` and `ignore` for pending Threads replies.

### Changed

- `unpublish_post()` and `delete_comment()` document Threads: delete a post or
  a reply of the account by its numeric media id (100 deletes per account and
  24 h). A Threads account connected before these permissions answers `403`
  `threads_reconnect_required`: reconnect Threads.

## 2.28.0

### Added

- `tiktok_ads_api(method, endpoint, ...)`: any TikTok Marketing API (v1.3)
  operation with the connected ad account (`params`, `body`, `files`,
  `advertiser_id`, `profile_username`, `confirm`, `idempotency_key`); answers
  TikTok's `data` as is. Created campaigns, ad groups and ads are paused;
  deletes and money operations need `confirm=True`.
- `list_tiktok_ads_operations(area=None, q=None)`: the operations
  `tiktok_ads_api` accepts.
- `get_tiktok_ads_capabilities()`: what the ad account has authorized per area
  and which areas need it to be reconnected.
- Typed methods for the full TikTok Ads API (371 new, generated from the spec):
  reports (async tasks, creative, benchmarks, Smart+ and GMV Max), measurement
  (Events API, pixels, offline/CRM sets, custom conversions, apps), Upgraded
  Smart+ and Smart Creative, campaign extras (copy, split tests, Reach &
  Frequency, search keywords, labels), audiences and targeting, DPA catalogs,
  GMV Max, stores and Showcase, creative library and tools, ad account and
  Business Center, leads, ad comments, blocked words and rules, e.g.
  `create_tiktok_ads_smart_plus_campaign`, `get_tiktok_ads_creative_report`,
  `list_tiktok_ads_business_center_asset_groups`, `upload_tiktok_ads_file`.
  Created objects are paused; deletes and money operations need `confirm=True`.
- Query fields the API reads as JSON (e.g. `metrics_fields`, `filtering`) take
  the list or dict itself; the SDK JSON-encodes it.
- Methods whose answer is JSON or a file
  (`get_tiktok_ads_business_center_invoice_task`,
  `download_tiktok_ads_report_task`, `download_tiktok_ads_mmm_request`,
  `download_tiktok_ads_change_log_task`) and `tiktok_ads_api("GET", ...)`
  return the parsed JSON, or the file as bytes (str for a text file), by the
  answer's `Content-Type`. A finished invoice task (`BILLING_REPORT`) answers
  the `.xlsx` file itself.
- The typed TikTok Ads methods follow the API:
  `get_tiktok_ads_gmv_max_report` needs `store_ids` and `dimensions`; audience
  apply, rule audiences, audience insights and hashtag date ranges document
  their values; `list_tiktok_ads_pixels` events carry `event_id` and
  `event_code`; identity ids of TikTok accounts are UUIDs;
  `upload_tiktok_ads_html_file`'s `file_name` must end in `.html` (default:
  the uploaded file's name).

## 2.27.2

### Added

- `create_autodm_rule()` covers TikTok, YouTube, Threads and Bluesky:
  `platform="tiktok"`, `"youtube"`, `"threads"` or `"bluesky"` (public reply
  under each new comment, polled), plus `reply_messages` (texts rotated with
  `reply_message`, up to 5 in total) and `monitoring_interval` (minutes,
  15-1440; YouTube 30 minimum). The returned rule carries a `polling` block.

## 2.27.1

### Added

- `create_autodm_rule()` covers Facebook Pages: `platform="facebook"`,
  `reply_mode` (`private_reply` by Messenger, the default; `public_reply`;
  `both` with `public_reply_message`) and `page_id` for Facebook connections
  that manage several Pages.

## 2.27.0

### Added

- Facebook Messenger DMs: `send_dm()`, `get_dm_conversations()` and
  `upload_dm_media()` take `platform="facebook"`. Messages go from the
  profile's connected Facebook Page (new `page_id` argument on `send_dm` and
  `get_dm_conversations` for another connected Page) to a PSID (`sender.id` of
  `dm_received`), inside Meta's 24-hour window (400 `dm_window_blocked`
  outside it): text up to 2000 characters, attachments (https `url` or
  `attachment_id` from `upload_dm_media`), up to 3 buttons (`{"title", "url"}`
  or `{"title", "payload"}`), up to 13 `quick_replies`, `reply_to` and
  `sender_action` `typing_on` / `typing_off` / `mark_seen`.

### Docs

- Facebook accounts connected before Messenger was available must reconnect
  Facebook once: 403 `messenger_reconnect_required`, with the link in
  `error.response["reconnect_url"]`.
- `codegen/openapi.json`: Messenger on `/dms/send`, `/dms/conversations` and
  `/dms/media`.

## 2.26.2

### Added

- `upload_video()` forwards `facebook_long_reel`: what Facebook does with a
  Reel longer than 90 s. `"video"` (the API default) publishes it whole as a
  regular Page video (`facebook_media_type` becomes `VIDEO`, with a warning in
  the result; `facebook_collaborators` and `facebook_is_ai_generated` are then
  ignored); `"trim"` cuts it to 90 s and keeps it a Reel, as before.

## 2.26.1

Fixes for API changes; no method is renamed and no argument removed.

### Changed

- `get_pinterest_boards()` takes `user=` (the name every other method uses)
  and sends the profile as `user` and as `profile`, so both the current and
  older API versions read it. The positional `profile` still works. With
  several Pinterest accounts and no profile, the API answers with the first
  one's boards and a `warning`.
- `send_dm()` always sends `recipient_id` as a string: an `int` is converted
  with `str()`. Instagram ids are larger than 2**53, so a JSON number loses
  digits in most other languages.
- Uploads forward `instagram_description`, the Instagram caption. The caption
  is `instagram_description`, else `instagram_title` (unless it is a copy of
  `title` and a description is sent), else `description`, else `title`; they
  are never joined.

### Docs

- `delete_comment()` and `comment_action()`: on Facebook pass `post_id` as
  `{page_id}_{post_id}`, as the comment listing returns it, so the API finds
  the comment's Page.
- `send_dm()`: the daily DM limit resets at 00:00 UTC and every attempt counts,
  AutoDM replies and private replies to comments included.

## 2.26.0

Pinterest Ads: run ads on your own Pinterest ad account (Pinterest charges the
spend; Upload-Post never does). Only additions: no existing method changes its
name, arguments or result.

### Added

- 31 methods under "Pinterest Ads": connect the ad account
  (`start_pinterest_ads_connection`, `list_pinterest_ads_grant_accounts`,
  `connect_pinterest_ads_account`, `list_pinterest_ads_accounts`,
  `get_pinterest_ads_account`, `disconnect_pinterest_ads_account`); campaigns, ad
  groups and ads (`create_pinterest_campaigns`, `create_pinterest_ad_groups`,
  `create_pinterest_ads`, one object or `items`, paused unless an item sets a
  status; `list_pinterest_*`, `update_pinterest_*`, and
  `pause_*`/`resume_*`/`archive_*` per level); metrics
  (`get_pinterest_ads_insights`); the Pins an ad can promote
  (`list_pinterest_ads_pins`); and the gateway to every other Pinterest API v5
  ads operation (`describe_pinterest_ads_api`, `get_pinterest_ads_api`,
  `post_pinterest_ads_api`, `patch_pinterest_ads_api`,
  `delete_pinterest_ads_api` with `confirm=True`).
- The ad account is chosen per call with `ad_account_id=` (sent as a query
  parameter, which the API reads like the `X-Ads-Account-Id` header) or
  `profile_username=`.
- README section "Pinterest Ads".
- codegen/openapi.json gets only the Pinterest Ads paths, its tag and their
  parameters and schemas from the published spec
  (docs.upload-post.com/openapi.json), plus the `ad_account_id` and
  `profile_username` query parameters on the operations that take the
  `X-Ads-Account-Id` header (the API reads both; the SDK sends no per-operation
  headers). Nothing else of the newer spec.

## 2.25.0

TikTok Ads: run ads on your own TikTok ad account (TikTok charges the spend;
Upload-Post never does). Only additions: no existing method changes its name,
arguments or result. Launch release: published when TikTok Ads is switched on
for every customer.

### Added

- 39 methods under "TikTok Ads": connect the ad account
  (`start_tiktok_ads_connection`, `list_tiktok_ads_accounts`,
  `get_tiktok_ads_account`, `list_tiktok_ads_grant_advertisers`,
  `connect_tiktok_ads_account`, `disconnect_tiktok_ads_account`); promote a post
  in one call (`boost_tiktok_post`: campaign + ad group + Spark Ad from
  `identity_id` + `post_id` of the TikTok account linked to the ad account,
  paused by default, `pause_all_levels=True` pauses the three) with
  `list_tiktok_ads_identities` and `list_tiktok_spark_posts`; campaigns, ad groups
  and ads (`create_tiktok_campaign`, `create_tiktok_adgroup`, `create_tiktok_ad`,
  `list_tiktok_campaigns`, `list_tiktok_adgroups`, `list_tiktok_ads`,
  `update_tiktok_campaign`, `update_tiktok_ad_group`, `update_tiktok_ad`, and
  `pause_*`/`resume_*`/`delete_*` per level, deletes with `confirm=True`); reports
  (`get_tiktok_ads_insights` and per campaign, ad group and ad); targeting
  (`list_tiktok_ads_locations`, `list_tiktok_ads_interests`), audiences
  (`list_tiktok_ads_audiences`, `create_tiktok_customer_file_audience` hashed
  with SHA-256 before it leaves Upload-Post, `create_tiktok_lookalike_audience`,
  `delete_tiktok_audience`) and creatives (`upload_tiktok_video_creative`,
  `upload_tiktok_image_creative`).
- README section "TikTok Ads".
- codegen/openapi.json gets only the TikTok Ads paths, its tag and the
  TiktokAdsAccount / TiktokAdsError schemas from the backend (sass-ai
  origin/staging 9ed25fa5); nothing else of the newer spec. sdk-map.json lists the
  39 operations under "available".

### Not included

- Boosting a post of the profile's own TikTok connection without the linked
  ad-account identity (Upload-Post generating the Spark authorization code): it
  needs a TikTok permission Upload-Post does not have. The tests fail if it
  reaches the SDK.

## 2.24.0

Phone numbers: fix a declined identity review without paying again, and
shareable KYC links for your customers. Only additions: no existing method
changes its name, arguments or result. Until phone numbers are available for
your account, the API answers `403 phone_numbers_not_available`.

### Added

- `get_phone_number_kyc_remediation` (what the identity review declined,
  `needs_fix`, the fields to send again and the reviewer thread),
  `remediate_phone_number_kyc` (send only the corrections; never charges again;
  `phone_number` when the number is gone, 409 `phone_number_unavailable` with
  `keeps_payment: true`; 409 `phone_number_remediation_in_progress` and 503
  `phone_numbers_capacity` keep the payment, try again later; `order` can be
  `order_unknown`) and `reply_phone_number_kyc_reviewer` (message and
  attachments to the reviewer).
- `create_phone_number_kyc_link` (white-label hosted page, single use, 7 days:
  `branding`, `redirect_url`, `language`; the purchase is billed to your account),
  `list_phone_number_kyc_links` and `revoke_phone_number_kyc_link` (guide:
  https://docs.upload-post.com/guides/phone-number-kyc-link).
- `immediate_start_consent` on `purchase_phone_number` and `submit_phone_number_kyc`:
  required (true) for consumers (`end_user.type` `individual`), who ask to start
  the service within the 14-day withdrawal period; without it 400
  `immediate_start_consent_required`. Ignored for businesses. Terms version
  examples are 2026-11-28.
- Webhook events (opt-in): `phone_number_kyc_comment` (`comment`) and
  `phone_number_kyc_resubmitted` (`order`), in the `update_notification_config`
  docs.
- README: "Fix a declined identity review" and "Let your customers verify their
  identity with a link".

### Changed

- A declined identity review no longer refunds at once: `regulatory_declined`
  keeps the payment and pauses the monthly charge; fix it with
  `remediate_phone_number_kyc`. Not fixed within 30 days, or released, the purchase
  is cancelled and refunded. The docs of `submit_phone_number_kyc`,
  `release_phone_number` and the README say so.

## 2.23.0

Phone numbers: buy a number inside Upload-Post and use it for WhatsApp, SMS and
calls (paid plans only; no emergency calls). Only additions: no existing method
changes its name, arguments or result. Until phone numbers are available for
your account, the API answers `403 phone_numbers_not_available`.

### Added

- `get_phone_numbers_config`, `list_phone_number_countries`,
  `search_available_phone_numbers`, `purchase_phone_number` (idempotent on
  `purchase_intent_id`; `end_user`, `accept_terms`, `terms_version`; 202 `kyc_required`,
  `pending_regulatory` or `pending_payment`),
  `get_phone_number_kyc_fields` and `submit_phone_number_kyc` (identity documents
  base64-encoded in `documents`), `list_phone_numbers`, `get_phone_number`,
  `release_phone_number` (final; `confirm=True` is a required argument),
  `get_phone_number_port_out_info`.
- `update_phone_number_voice` (forwarding, voicemail, recording, transcription),
  `send_phone_number_sms`, `list_phone_number_messages`, `list_phone_number_calls`,
  `list_phone_number_codes` and `prepare_phone_number_whatsapp` (receive the WhatsApp
  code by phone call), `get_phone_numbers_usage`. Prices and usage are in the account's
  billing currency (USD, EUR or GBP, same amount; `currency` in the answers).
- Webhook events (opt-in): `sms_received`, `call_received`, `voicemail_received`,
  `phone_number_activated`, `phone_number_declined`, `phone_number_released`,
  `phone_number_port_out` (`update_notification_config` docs and the webhook
  subscription events).
- README section "Phone numbers" (how the price of a number is set, with worked examples).

## 2.22.0

Covers the API features switched on in production on 2026-11-25, and only
those. Only additions: no existing method changes its name, arguments or result.

### Added

- Facebook Pages: `get_facebook_insights` (Page, post and video),
  `list_facebook_page_ratings`, `list_facebook_page_tagged_posts`,
  `list_facebook_video_captions` / `update_facebook_video_captions` (upload, set default or
  delete); `upload_text` `facebook_backdated_time` and `facebook_backdated_time_granularity`.
- Pinterest: `read_pinterest_api`, `post_pinterest_api`, `patch_pinterest_api`,
  `delete_pinterest_api` (Pinterest API v5 boards, board sections and Pins).
- TikTok: `create_comment` `image_url`; `get_suggestions` `type="trending"` and `personalized`.
- Threads: `threads_gif_id`, `threads_spoiler_media`, `threads_text_spoilers`,
  `threads_ghost_post` and `list_threads_ghost_posts`.
- Instagram: `list_instagram_stories`, `list_instagram_tagged_media`; `upload_photos` with a
  single video takes `cover_url`, `thumb_offset`, `share_to_feed` and `audio_name`;
  `user_tags` also on a video Story; `create_comment` posts a top-level comment on your own
  post (`post_id`/`post_url` without `comment_id`); comments carry `like_count` and `hidden`;
  `get_analytics` returns `breakdowns_detail` and post analytics `profile_activity`,
  `profile_activity_breakdown` and `reels_skip_rate` (documented);
  `get_instagram_messaging_profile`, `set_instagram_messaging_profile` and
  `delete_instagram_messaging_profile` (ice breakers and persistent menu).
- WhatsApp: `send_dm` `flow`, `carousel`, `location_request`, `call_button` (documented;
  sent as given); blocked users, commands and ice breakers, number (display name, PIN,
  quality, limit), analytics and templates (`edit_whatsapp_template`,
  `list_whatsapp_template_library`).
- X: `get_x_mentions`, `read_x` (search and counts, likers, reposters, quotes, bookmarks,
  followers and following, lists, trends, analytics), `manage_x_lists`; `post_action`
  `unrepost` / `bookmark` / `unbookmark`, `comment_action` `hide` / `unhide` of a reply;
  upload fields `x_video_title`, `x_video_description`, `x_video_cta*` (videos) and
  `x_clip_post_id`, `x_clip_start_seconds`, `x_clip_end_seconds` (text posts). Bookmarks,
  lists, followers/following, likers, `reposts_of_me` and hiding replies need an X account
  connected or reconnected on or after 2026-11-25 (otherwise `403 x_reconnect_required`).

### Changed

- `set_youtube_oauth_client` is deprecated: the API no longer documents it, but it still
  answers.

## 2.21.1

### Changed

- DM docs list the networks that work today: Instagram, WhatsApp, Bluesky and
  Telegram.

## 2.21.0

WhatsApp DMs, fully covered. WhatsApp is open to every account; it is a
messaging channel only (it never publishes posts). Only additions.

### Added

- `upload_dm_media(user, file, platform=None, type=None, page_id=None,
  filename=None, content_type=None, **fields)`: multipart upload to
  `POST /dms/media` (the MIME type is guessed from the file name); send the
  answer's `type` and `media_id` in `send_dm` attachments.
- Templates: `list_dm_templates`, `create_dm_template`, `delete_dm_template`
  (`/dms/templates`).
- WhatsApp Business profile: `get_whatsapp_business_profile`,
  `update_whatsapp_business_profile` (optional photo `file`, sent as multipart).
- WhatsApp QR codes / short links: `list_whatsapp_qr_codes`,
  `create_whatsapp_qr_code`, `delete_whatsapp_qr_code`.

### Changed

- `send_dm` docstring documents every WhatsApp field and the 24-hour window
  rule; Messenger is documented as a limited rollout (403
  `messenger_not_enabled`).
- `DELETE` requests can carry a query string (used by the template and QR
  deletes).

## 2.18.0

The client now covers every operation of the Upload-Post OpenAPI spec (467).
Only additions, plus one fix: no other method changes its name, arguments or
result.

### Added

- 180 methods generated from the OpenAPI spec (`codegen/openapi.json`) by
  `codegen/generate.py` (required fields are arguments, the rest `**params`):
  - Webhook subscriptions: `create_webhook_subscription`, `list_webhook_subscriptions`,
    `get_webhook_subscription`, `delete_webhook_subscription`, `test_webhook_subscription`.
  - Post approvals: `list_post_approvals`, `get_post_approval`, `edit_post_approval`,
    `withdraw_post_approval`, `approve_post_approval`, `reject_post_approval`, and for
    the end client (profile JWT as `token`) `list_client_post_approvals`,
    `approve_client_post_approval`, `reject_client_post_approval`.
  - Teams: `get_team_roles`, `list_team_audit`.
  - ChatGPT Ads (32 methods), FFmpeg jobs (`create_ffmpeg_job`,
    `get_ffmpeg_job_status`, `download_ffmpeg_result`, `get_ffmpeg_consumption`),
    Bluesky lists, starter packs, feeds and group chats, DM media download,
    Telegram gifts, payments, business account and stories, Google Business
    admins, invitations, locations, notifications and verification, YouTube
    Analytics, Reporting and push notifications, Pinterest boards and sections,
    Reddit subreddits, flairs, post types and detailed posts, Facebook page info,
    connection of credential-based platforms (`connect_*_credentials`), Facebook /
    LinkedIn page pinning, `disconnect_social_account`, `start_oauth_connection`,
    `get_current_user`, `get_user_profile`, `rename_user_profile`, scheduled post
    detail, thumbnail and preview, resumable media uploads, `analyze_shorts`,
    `rewrite_captions`, `send_feedback`, `test_notifications`, Instagram / Threads
    publishing limits.
  - Methods whose operation the spec marks `x-availability: not_generally_available`
    say so in their docstring and in the README (generated methods and, in their
    own table, the hand-written ones): they answer an error (usually HTTP 503)
    until the feature is switched on for the account.
  - The six deprecated aliases of the spec (POST/PATCH copies of Google Business
    routes the client already calls with the right verb) are left out on purpose.
- Upload fields the API accepts and the client dropped: `reddit_title`,
  `exclude_reply_user_ids`, `telegram_allow_paid_broadcast`, `telegram_send_title`,
  `share_mode` (Instagram Trial Reels), `thumbnail` (YouTube, a local file),
  `cover_image` (Instagram, a local file), `first_comment_media` on `upload_video`,
  and on `upload_document` `platforms=["telegram"]` (default still LinkedIn only)
  with the Telegram fields.
- `UploadPostError.error_type` (the `error_type` of the answer, where the API sends one).
- `generate_jwt(..., client_approval=True|False)`: lets the end client approve
  posts from the connect page (post approvals, not generally available yet).
- Docs for the new answers: uploads by an Editor or Contributor team member
  (HTTP 202 `pending_approval`, `approval_id`, `approval_status`), `role` /
  `profiles` in `list_team_members` and `list_shared_accounts`, `configured` in
  `get_queue_settings`, `client_approval` in `validate_jwt`. README: roles and
  post approvals, and reading Telegram DMs (`get_dm_conversations`).

### Fixed

- `first_comment_media` URLs: the API reads `first_comment_media[]` from uploaded
  files only. A URL used to fail with "First comment media file not found"; now
  `upload_video`, `upload_photos` and `upload_text` download it (a plain request,
  without the API key) and send it as a file. A URL that cannot be downloaded
  raises `UploadPostError` naming it, before the upload is sent. Local paths
  work as before; bytes are accepted too.

- `validate_jwt` always failed with HTTP 405: it sent a POST with the token in
  the body. It now sends the GET with `Authorization: Bearer <jwt>` the API
  expects (same arguments and result).

### Tests

- `tests/test_openapi_coverage.py`: every operation of the spec has a method and
  each method sends the HTTP method and path of its operation; the generated code
  is up to date with the spec.
- `tests/test_upload_fields.py`: the uploads send every form field the spec gives them.
- `tests/test_resource_endpoints.py`: `generate_jwt` sends every body field of the spec.
- `.github/workflows/test.yml` runs the tests and the checks on every push and
  pull request.
