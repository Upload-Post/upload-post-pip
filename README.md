# Upload-Post SDK for Python

Official Python client for the [Upload-Post API](https://www.upload-post.com) - Cross-platform social media upload.

Upload videos, photos, text posts, and documents to **TikTok, Instagram, YouTube, LinkedIn, Facebook, Pinterest, Threads, Reddit, Bluesky, Discord, Telegram, X (Twitter), Slack, Mastodon, Nostr, Lemmy, Dev.to, Hashnode, WordPress, Whop, and Listmonk** with a single API.

## Installation

```bash
pip install upload-post
```

## Quick Start

```python
from upload_post import UploadPostClient

client = UploadPostClient("YOUR_API_KEY")

# Upload a video to multiple platforms
response = client.upload_video(
    "video.mp4",
    title="Check out this awesome video! 🎬",
    user="my-profile",
    platforms=["tiktok", "instagram", "youtube"]
)

print(response)
```

### Timeouts and retries

Every request has a timeout: 60 seconds by default, and 10 minutes for uploads
and other requests that send or download a file (a synchronous upload waits on
the server before it answers, and a big video takes minutes to send). A
request that runs out raises `UploadPostError` with `status_code` `None`.
Change them in seconds (`None` or `0` = no limit):

```python
client = UploadPostClient("YOUR_API_KEY", timeout=30, upload_timeout=1800)
```

A timed-out upload may still have reached the API. Give every upload an
`idempotency_key` (sent as the `Idempotency-Key` header) and reuse it when you
retry: the API returns the first upload instead of publishing it twice.

```python
import uuid

key = str(uuid.uuid4())  # once, outside the retry loop
client.upload_video("video.mp4", title="Hi", user="my-profile",
                    platforms=["tiktok"], idempotency_key=key)
```

## Features

- ✅ **Video Upload** - TikTok, Instagram, YouTube, LinkedIn, Facebook, Pinterest, Threads, Bluesky, Discord, Telegram, X, Mastodon, WordPress
- ✅ **Photo Upload** - TikTok, Instagram, LinkedIn, Facebook, Pinterest, Threads, Reddit, Bluesky, Discord, Telegram, X, Mastodon, Lemmy, WordPress
- ✅ **Text Posts** - X, LinkedIn, Facebook, Threads, Reddit, Bluesky, Discord, Telegram, Slack, Mastodon, Nostr, Lemmy, Dev.to, Hashnode, WordPress, Whop, Listmonk
- ✅ **Document Upload** - LinkedIn (PDF, PPT, PPTX, DOC, DOCX)
- ✅ **Scheduling** - Schedule posts for later
- ✅ **Posting Queue** - Add posts to your configured queue
- ✅ **First Comments** - Auto-post first comment after publishing
- ✅ **Analytics** - Get engagement metrics
- ✅ **Audience** - Who follows a profile, per platform
- ✅ **Suggestions** - Hashtags and searches to post about, per platform
- ✅ **Comments** - Read, reply, moderate; replies under a comment on TikTok, Threads, YouTube, Instagram, Facebook and LinkedIn
- ✅ **Direct Messages** - Instagram, WhatsApp (messaging only: WhatsApp does not publish posts), Bluesky and Telegram bot DMs
- ✅ **AutoDM rules** - Account-wide Instagram comment/story/keyword DMs
- ✅ **Webhook deliveries** - 7-day delivery log and redelivery
- ✅ **Phone numbers** - Buy a number for WhatsApp, SMS and calls (paid plans; no emergency calls)
- ✅ **Full Type Hints**

## API Reference

### Upload Video

```python
response = client.upload_video(
    "video.mp4",
    title="My awesome video",
    user="my-profile",
    platforms=["tiktok", "instagram", "youtube"],
    
    # Optional: Schedule for later
    scheduled_date="2024-12-25T10:00:00Z",
    timezone="Europe/Madrid",
    
    # Optional: Add first comment
    first_comment="Thanks for watching! 🙏",
    
    # Optional: Platform-specific settings
    disable_comment=False,  # TikTok
    media_type="REELS",  # Instagram
    privacyStatus="public",  # YouTube
    tags=["tutorial", "coding"],  # YouTube
)
```

### Upload Photos

```python
# Upload single or multiple photos
response = client.upload_photos(
    ["photo1.jpg", "photo2.jpg", "https://example.com/photo3.jpg"],
    title="Check out these photos! 📸",
    user="my-profile",
    platforms=["instagram", "facebook", "x"],
    
    # Optional: Add to queue instead of posting immediately
    add_to_queue=True,
    
    # Platform-specific
    media_type="IMAGE",  # Instagram: IMAGE or STORIES
    facebook_page_id="your-page-id",
)
```

### Upload Text Posts

```python
response = client.upload_text(
    title="Just shipped a new feature! 🚀 Check it out at example.com",
    user="my-profile",
    platforms=["x", "linkedin", "threads"],
    
    # Optional: Create a poll on X
    poll_options=["Option A", "Option B", "Option C"],
    poll_duration=1440,  # 24 hours in minutes
    
    # Optional: Post to a LinkedIn company page
    target_linkedin_page_id="company-page-id",
)
```

### Upload Documents (LinkedIn)

```python
response = client.upload_document(
    "presentation.pdf",
    title="Q4 2024 Report",
    user="my-profile",
    description="Check out our latest quarterly results!",
    visibility="PUBLIC",
    target_linkedin_page_id="company-page-id",  # Optional: post to company page
)

# Any file up to 50 MB to Telegram (or both, with platforms=["linkedin", "telegram"])
client.upload_document("archive.zip", title="Files", user="my-profile", platforms=["telegram"])
```

### Upload fields added in 2.22.0

- **Threads**: `threads_gif_id` (text posts, a GIPHY id), `threads_spoiler_media`
  (images, videos, carousels), `threads_text_spoilers` (`[{"offset", "length"}]`, up to
  10) and `threads_ghost_post` (a temporary text post; `list_threads_ghost_posts` shows
  when it expires).
- **Facebook** (text posts): `facebook_backdated_time` (a past Unix time or ISO 8601
  date) and `facebook_backdated_time_granularity` (`year`, `month`, `day`, `hour`, `minute`).
- **X**: `x_video_title`, `x_video_description`, `x_video_cta` (`visit_site`,
  `watch_now`, `app_install`), `x_video_cta_url`, `x_video_cta_app_store_id`,
  `x_video_cta_ipad_app_store_id`, `x_video_cta_play_store_id` (videos); `x_clip_post_id`,
  `x_clip_start_seconds`, `x_clip_end_seconds` (text posts: a clip of the video of
  another post of the account).
- **Instagram**: a single video sent with `upload_photos` is published as a Reel and
  takes `cover_url` (a URL), `thumb_offset`, `share_to_feed` and `audio_name`;
  `user_tags` also works on a video Story.

X reads and actions that need an X permission (bookmarks, lists, followers and following,
likers, `reposts_of_me`, hiding replies) only work with an X account connected or
reconnected on or after 2026-11-25; an older connection answers `403`
`x_reconnect_required` (reconnect X to grant them).

```python
client.upload_text(
    title="Guess what is coming",
    user="my-profile",
    platforms=["threads"],
    threads_ghost_post=True,
    threads_text_spoilers=[{"offset": 6, "length": 4}],
)
```

### Threads: places, Instagram Story share, reply approvals, geo-gating, search (2.29.0)

New upload fields for Threads (`upload_video`, `upload_photos` and `upload_text`):

- `threads_location_id` - tag a place: the numeric id from `search_threads_locations()`.
- `threads_share_to_instagram` / `threads_share_to_instagram_dark_mode` - also share the
  post to the account's Instagram Story; the result carries `crossreshare_to_ig_status`
  (`SUCCESS` / `FAILED`).
- `threads_enable_reply_approvals` - replies wait for your approval: list them with
  `list_threads_pending_replies()` and approve or ignore each with `comment_action()`.
- `threads_allowlisted_country_codes` - show the post only in these countries (a list or
  `"US,CA"`). Only accounts Meta made eligible: check
  `get_threads_geo_gating_eligibility()`.

```python
# Find a place and tag it, share to the Instagram Story, hold replies for approval
places = client.search_threads_locations("my-profile", q="Madrid")
client.upload_text(
    title="Hello from Madrid",
    user="my-profile",
    platforms=["threads"],
    threads_location_id=places["items"][0]["id"],
    threads_share_to_instagram=True,
    threads_enable_reply_approvals=True,
)

# Approve (or ignore) the replies that wait
pending = client.list_threads_pending_replies("my-profile", post_id="18012345678901234")
for reply in pending["items"]:
    client.comment_action(user="my-profile", platform="threads", action="approve",
                          comment_id=reply["id"])

# Geo-gating: only eligible accounts
if client.get_threads_geo_gating_eligibility("my-profile")["eligible"]:
    client.upload_text(title="US and Canada only", user="my-profile", platforms=["threads"],
                       threads_allowlisted_country_codes=["US", "CA"])

# Mentions, keyword and topic tag search, public profiles
mentions = client.list_threads_mentions("my-profile", limit=25)
found = client.search_threads_posts("my-profile", q="upload-post", search_type="RECENT")
recent = client.list_threads_recent_searches("my-profile")
profile = client.lookup_threads_profile("threads", user="my-profile")["profile"]
posts = client.list_threads_profile_posts("threads", user="my-profile", limit=10)

# Delete a Threads post, or a reply of the account
client.unpublish_post("my-profile", "threads", "18012345678901234")
client.delete_comment(user="my-profile", platform="threads", comment_id="18023456789012345")
```

Lists answer `items`, `next_cursor`, `previous_cursor` and `has_more` (pass `after` /
`before` for the next page). Keyword search counts against Threads' 2,200 queries per
user and 24 h, profile lookups against 1,000; Threads allows 100 deletes per account and
24 h. A Threads account connected before these permissions answers `403`
`threads_reconnect_required`: reconnect Threads to grant them.

### Instagram music on Reels (2.30.0)

Find a track in Instagram's library and publish a Reel with it:

```python
# Trending music (no q), a search, or original sounds from Reels
trending = client.search_instagram_audio("my-profile")
found = client.search_instagram_audio("my-profile", q="summer vibes")
sounds = client.search_instagram_audio("my-profile", audio_type="original_sound", q="cooking")

# Publish the Reel with the audio_id of a result
client.upload_video(
    "/path/to/video.mp4",
    title="Golden hour at the beach",
    user="my-profile",
    platforms=["instagram"],
    media_type="REELS",
    instagram_audio_id=found["audio"][0]["audio_id"],
    instagram_audio_volume=80,  # music, 1-100
    instagram_video_volume=20,  # the video's own sound, 1-100
)
```

### Instagram polls, comment prompts, paid partnership and reads (2.31.0)

These need the newer Instagram connection. An account connected before it answers
`400` `instagram_reconnect_required` with `connect_url` (with nothing published):
reconnect Instagram once.

```python
# A poll (2-4 options, 1-25 characters each; the caption is the question).
# Feed photos, carousels and Reels, not Stories. One poll or prompt per post.
client.upload_photos(
    ["/path/to/photo.jpg"],
    title="Which colour should we launch next?",
    user="my-profile",
    platforms=["instagram"],
    instagram_poll=["Green", "Blue", "Orange"],
    instagram_poll_extended=True,  # stay open longer than the default 3 days
)

# A comment prompt: the caption becomes a prompt answered in the comments
client.upload_video("/path/to/reel.mp4", title="Show us your desk setup", user="my-profile",
                    platforms=["instagram"], instagram_comment_prompt=True)

# The "Paid partnership" label, naming up to 2 brands by Instagram user id
brand = client.get_instagram_business_discovery("my-profile", "examplebrand", media_limit=6)
client.upload_video("/path/to/reel.mp4", title="Our new collection", user="my-profile",
                    platforms=["instagram"], instagram_paid_partnership=True,
                    instagram_sponsor_ids=[brand["account"]["id"]])

# Results of a post (media_id = the Instagram media id of the post)
poll = client.get_instagram_poll_results("my-profile", "17900000000000000")
answers = client.list_instagram_prompt_responses("my-profile", "17900000000000000", limit=25)

# Collaboration invites and the posts this account co-authors
invites = client.list_instagram_collaboration_invites("my-profile")
client.answer_instagram_collaboration_invite("my-profile", invites["items"][0]["media_id"], True)  # False = decline
collabs = client.list_instagram_collaborative_media("my-profile", limit=20)

# Copyright check of a published video or Reel (a photo answers instagram_copyright_video_only)
check = client.get_instagram_copyright_check("my-profile", "17900000000000000")
```

Lists answer `items` and `next_cursor` (pass it as `after` for the next page).
Instagram post analytics of these accounts also carry `shares_count`,
`saved_count`, `reposts_count`, `total_like_count`, `total_comments_count` and
`total_views_count` in `post_metrics` when Instagram returns them.

Each result has `audio_id`, `title`, `display_artist`, `duration_in_ms`, `audio_type` and
`on_platform_audio_preview_link`; `audio_id=` returns one audio's details. Music works on
Reels only (`instagram_audio_reels_only` otherwise) and needs the current Instagram
connection: the Instagram account lists `audio` in `capabilities`. An account connected
before it answers `400` `instagram_reconnect_required` with `connect_url`: open it to
reconnect that profile's Instagram once (white label: send your user a new connection
link for the profile with `generate_jwt()`). Same Instagram account; posts, schedules and
settings stay as they are. Docs:
[Instagram Music for Reels](https://docs.upload-post.com/api/instagram-audio).

### Check Upload Status

For async uploads, check the status using the request_id:

```python
status = client.get_status("request_id_from_upload")
print(status)
```

For scheduled or queued posts, check the status using the job_id:

```python
status = client.get_job_status("job_id_from_scheduled_post")
print(status)
```

### Get Upload History

```python
history = client.get_history(page=1, limit=20)
print(history)
```

### Scheduled Posts

```python
# List all scheduled posts
scheduled = client.list_scheduled()

# Edit a scheduled post
client.edit_scheduled(
    "job-id",
    scheduled_date="2024-12-26T15:00:00Z",
    timezone="America/New_York",
)

# Fix the text in place (only the platforms listed change)
client.edit_scheduled(
    "job-id",
    platform_content={"instagram": {"caption": "New Instagram caption"}},
)

# Change any other option by its API form name (None removes it), schedule the
# video natively on YouTube, or replace the Reels cover
client.edit_scheduled(
    "job-id",
    fields={"privacyStatus": "unlisted", "disable_comment": True},
    youtube_publish_at="2026-11-01T09:00:00Z",
    cover_image_base64="data:image/jpeg;base64,...",  # or remove_cover=True
)

# Cancel a scheduled post
client.cancel_scheduled("job-id")
```

### User Management

```python
# List all profiles
users = client.list_users()

# Create a new profile (409 "Username already in use" if it exists,
# 403 PROFILE_LIMIT_REACHED at the plan's profile limit)
client.create_user("new-profile")

# Delete a profile
client.delete_user("old-profile")

# Generate JWT for platform integration (white-label)
jwt = client.generate_jwt(
    "my-profile",
    redirect_url="https://yourapp.com/callback",
    platforms=["tiktok", "instagram"],
    # Optional: force the connection page language for this profile.
    # Supported: "en", "es", "de", "fr", "pt", "pl", "tr". When omitted, the page
    # auto-detects the visitor's browser language and falls back to English.
    language="es",
    # Optional: override individual connection-page strings. Flat dict of i18n
    # dot-path keys to strings. Max 100 entries, keys ^[a-zA-Z0-9_.]+$, values
    # up to 300 chars. Echoed back in the "profile" object of validate_jwt.
    ui_labels={
        "connect.title": "Link your accounts",
        "connect.subtitle": "Publish everywhere from one place",
    },
)
```

### Get Analytics

```python
analytics = client.get_analytics(
    "my-profile",
    platforms=["instagram", "tiktok"],
)
print(analytics)

# Instagram returns two audience breakdowns with the same shape
# ("age", "gender", "country", "city"):
print(analytics["analytics"]["instagram"]["follower_demographics"])
print(analytics["analytics"]["instagram"]["engaged_audience_demographics"])
```

### Post Analytics and TikTok drafts

```python
# Every platform the upload went to, or just one of them
stats = client.get_post_analytics("REQUEST_ID")
tiktok = client.get_post_analytics("REQUEST_ID", platform="tiktok")

# Any post of the account by its native id (e.g. one returned by get_media)
client.get_post_analytics_by_platform_id("7412345678901234567", "tiktok", "my-profile")
```

A TikTok upload sent to drafts (`post_mode="MEDIA_UPLOAD"` or
`tiktok_upload_to_draft=True`) has no post until the creator publishes it from
the TikTok app. Call `get_post_analytics(request_id)` after that: Upload-Post
asks TikTok which post came from the draft, then returns its metrics and fills
in `platform_post_id` and `post_url`.

- While the draft is still in the inbox, `post_metrics_error` says so. That
  answer is reused for a while (about 5 minutes for a fresh upload, up to 6
  hours for one several days old); after 30 days without a post Upload-Post
  stops asking.
- TikTok only gives the post id once the post is **public** and moderated. A
  draft published as private never gets per-post analytics.
- TikTok rows carry `original_publish_id` (the upload's TikTok `publish_id`),
  here and in `get_cached_post_analytics`. `post_url` is empty when the
  account's @username is not known.

### Cached Post Analytics

Replays per-post metrics already fetched, instead of calling the platforms again. Only contains posts previously fetched through a live per-post endpoint; there is no background refresh, so captured_at is the last time that post was read live. Not subject to the live
calls, so it is not subject to the live post-analytics rate limit
(100 requests / 5 minutes). Use it to page through a profile's post history.

```python
cursor = None
while True:
    page = client.get_cached_post_analytics(
        "my-profile",
        platform="youtube",   # optional: instagram, tiktok, youtube, facebook, linkedin, threads, pinterest, reddit
        limit=50,             # default 50, max 200
        since="2026-06-01",   # defaults to 30 days ago
        until="2026-07-01",   # defaults to today
        cursor=cursor,
    )
    for post in page["posts"]:
        print(post["platform"], post["post_id"], post["metrics"])
    cursor = page["next_cursor"]
    if not cursor:
        break
```

### Get Media

Retrieve recent posts from a connected social account. Supported platforms:
`instagram`, `tiktok`, `youtube`, `linkedin`, `facebook`, `x`, `threads`,
`pinterest`, `bluesky`, `reddit`.

```python
# Personal LinkedIn profile (default for non-org accounts):
media = client.get_media("linkedin", "my-profile")

# Force the personal profile of an account connected as an org admin:
media = client.get_media("linkedin", "my-profile", page_urn="me")

# Target a specific LinkedIn organization page:
media = client.get_media("linkedin", "my-profile", page_urn="12345")
```

The response carries a `pagination` object — `{"limit": ..., "next_cursor": ...,
"has_more": ...}`, with `next_cursor` `None` and `has_more` `False` on the last
page:

```python
cursor = None
while True:
    page = client.get_media("instagram", "my-profile", limit=50, cursor=cursor)
    print(len(page["media"]))
    cursor = page["pagination"]["next_cursor"]
    if not cursor:
        break
```

`limit` defaults to 25 and is clamped to 1-100, with per-platform caps of 20 for
TikTok and 50 for YouTube. **LinkedIn, Discord and Telegram do not support
cursors** — they accept `limit` only, and passing a `cursor` returns HTTP 400.

### Helper Methods

```python
# Get Facebook pages for a profile
fb_pages = client.get_facebook_pages("my-profile")

# Get LinkedIn pages for a profile
li_pages = client.get_linkedin_pages("my-profile")

# Resolve any LinkedIn company Page to the urn + exact name a mention needs
org = client.resolve_linkedin_organization(
    "my-profile", "https://www.linkedin.com/company/linkedin/"
)
print(org["urn"], org["name"], org["mention"])  # urn:li:organization:1337 LinkedIn @[LinkedIn](urn:li:organization:1337)

# Get Pinterest boards for a profile (sent as `user`; with several Pinterest
# accounts and no profile, the API returns the first one's boards + `warning`)
boards = client.get_pinterest_boards(user="my-profile")

# TikTok: trending Commercial Music Library tracks
music = client.get_tiktok_trending_music(
    "my-profile", genre="POP", country_code="ES", date_range="7DAY"
)

# TikTok: find a track by song or artist
found = client.search_tiktok_music("my-profile", q="bad bunny", country_code="ES")

# TikTok: search locations to tag
locations = client.get_tiktok_locations("my-profile", "Madrid")

# Instagram: music for Reels (pass audio_id as instagram_audio_id on upload_video)
ig_music = client.search_instagram_audio("my-profile", q="summer vibes")
```

### Comments

The same methods cover every platform that has comments — Instagram, Facebook,
YouTube, LinkedIn and TikTok. There is no per-network method: the endpoint
answers one question and `platform` says who to ask.

```python
# Read the comments on a post. TikTok has no post-URL lookup: pass the video id.
comments = client.get_post_comments(
    user="my-profile",
    platform="tiktok",
    post_id="7412345678901234567",
    limit=20,
)

# Read the replies hanging from one of them — same question, one more parameter
replies = client.get_post_comments(
    user="my-profile",
    platform="tiktok",
    post_id="7412345678901234567",
    comment_id="7412345678909999999",
)

# Same on Instagram, Facebook and LinkedIn (company Pages). On LinkedIn pass the
# comment_urn from the listing; a bare id is only looked up in the first 250.
replies = client.get_post_comments(
    user="my-profile",
    platform="linkedin",
    post_id="urn:li:share:7500811262105264139",
    comment_id="urn:li:comment:(urn:li:activity:7500811262105264139,7503818768586981376)",
)

# Comment on the post, or reply to a comment
client.create_comment(
    user="my-profile",
    platform="tiktok",
    post_id="7412345678901234567",
    message="Thanks for watching!",
)
client.create_comment(
    user="my-profile",
    platform="tiktok",
    comment_id="7412345678909999999",
    message="Glad you liked it",
)

# Delete one
client.delete_comment(
    user="my-profile", platform="tiktok", comment_id="7412345678909999999"
)
```

You can also have the first comment posted for you right after publishing, with
`first_comment` for every platform or `tiktok_first_comment` for TikTok alone.

On TikTok all of this needs the `comments` capability, which the account grants
when it connects — see
[What a TikTok connection can do](#what-a-tiktok-connection-can-do-capabilities).

Replies (`comment_id`) work on TikTok, Threads, YouTube, Instagram, Facebook and
LinkedIn (company Pages only); `post_id` is still required. X and Bluesky answer
`platform_not_supported`. Error codes you can branch on with
`UploadPostError.error_code`:

| `error_code` | Status | Meaning |
| --- | --- | --- |
| `invalid_comment_id` | 400 | Wrong format (Instagram: digits; Facebook: `{post}_{comment}`; LinkedIn: digits or the `comment_urn`) |
| `invalid_cursor` | 400 | LinkedIn replies: `after` must be the number from `next_cursor` |
| `comment_not_found` | 404 | Instagram/Facebook do not know the comment (one without replies is a 200 with an empty list) |
| `linkedin_comment_not_found` | 404 | Bare LinkedIn id not among the post's first 250 comments: pass the `comment_urn` |
| `linkedin_personal_not_supported` | 403 | Personal LinkedIn profile: LinkedIn only lets us read company Pages |
| `linkedin_page_access_denied` | 403 | The member who connected LinkedIn is no longer an admin of the Page |

#### Moderating a comment: hide, like, pin

`comment_action()` does the three and undoes them, on any platform that
supports it. Each action carries its own inverse, and `post_id` is only sent
when the platform needs it:

```python
client.comment_action(
    user="my-profile", platform="tiktok", action="hide",
    comment_id="7412345678909999999", post_id="7412345678901234567",
)
client.comment_action(
    user="my-profile", platform="tiktok", action="like",
    comment_id="7412345678909999999",
)
client.comment_action(
    user="my-profile", platform="tiktok", action="unpin",
    comment_id="7412345678909999999", post_id="7412345678901234567",
)
```

| `action` | Undo | `post_id` |
| --- | --- | --- |
| `hide` | `unhide` | required |
| `like` | `unlike` | not sent |
| `pin` | `unpin` | required |

On Threads, `action="approve"` or `"ignore"` answers a pending reply of a post published
with `threads_enable_reply_approvals=True` (see `list_threads_pending_replies()`);
`hide` / `unhide` work on any reply.

### Direct Messages

One pair of methods for every messaging platform: `instagram`, `facebook`
(Messenger), `whatsapp` and `bluesky`. `send_dm` also sends from your own
Telegram bot (`platform="telegram"`) to people who started it, and
`get_dm_conversations(platform="telegram", ...)` reads them once the bot's
updates are turned on.

```python
# Instagram: by the person's Instagram-scoped id, inside the 24-hour window
client.send_dm("my-profile", "instagram", recipient_id="1784...", message="Thanks!")

# Bluesky: by handle, DID or profile link. Links, #hashtags and @mentions are clickable
sent = client.send_dm(
    "my-profile", "bluesky",
    recipient_id="alice.bsky.social",
    message="Our new guide: https://example.com/guide",
)

# Share a Bluesky post, reply to a message, or act on one (no DM quota used)
client.send_dm("my-profile", "bluesky", recipient_id="alice.bsky.social",
               message="Look at this",
               attachments={"type": "post", "url": "https://bsky.app/profile/alice.bsky.social/post/3l5t..."})
client.send_dm("my-profile", "bluesky", conversation_id=sent["conversation_id"],
               sender_action="react", message_id=sent["message_id"], reaction="🔥")
client.send_dm("my-profile", "bluesky", conversation_id=sent["conversation_id"],
               sender_action="mark_read")

# Read conversations (Bluesky: at most 25 per page)
page = client.get_dm_conversations("my-profile", "bluesky", messages_limit=5)
for convo in page["conversations"]:
    print(convo["id"], convo.get("status"), convo.get("unread_count"))

# Bluesky-only filters: one conversation and its older messages, requests, unread
client.get_dm_conversations("my-profile", "bluesky", conversation_id="3l5ttwb6ycx2f",
                            messages_cursor="...")
client.get_dm_conversations("my-profile", "bluesky", status="request", read_state="unread")
```

Any other `/dms/send` field (WhatsApp `template`, `location`, `contacts`,
`list`, `cta_url`...) goes through as a keyword
argument, dicts and lists as JSON. **Bluesky DMs need an app password created with "Allow access to your
direct messages"** (Bluesky > Settings > Privacy and security > App passwords),
then reconnect Bluesky with it; otherwise the API answers 403
`bluesky_dm_scope_missing`. Other Bluesky codes:

| `error_code` | Status | Meaning |
| --- | --- | --- |
| `bluesky_recipient_unavailable` | 403 | The recipient does not accept your DM (`reason`: `MessagesDisabled`, `NotFollowedBySender`, `BlockedActor`...). No quota used |
| `bluesky_recipient_not_found` / `bluesky_conversation_not_found` / `bluesky_post_not_found` | 404 | Unknown handle, conversation or shared post |
| `bluesky_message_too_long` | 400 | More than 1000 characters. Nothing sent |
| `bluesky_rejected` | 400 | Bluesky refused it (e.g. a reaction that is not a single emoji) |
| `bluesky_reauth_required` | 401 | Reconnect Bluesky |
| `bluesky_rate_limited` | 429 | Wait `retry_after` seconds |
| `bluesky_chat_unavailable` / `bluesky_edge_rate_limited` | 502 / 503 | Nothing was sent; retry later |
| `bluesky_send_unconfirmed` | 504 | **It may have been sent.** Do not retry automatically: read the conversation first |

#### Facebook Messenger DMs

`platform="facebook"` is Messenger: it writes from the profile's connected
Facebook Page (`page_id` picks another connected Page). `recipient_id` is the
person's PSID, the `sender.id` of the `dm_received` webhook. As on Instagram,
you can only answer inside **Meta's 24-hour window** after the person's last
message; outside it the API answers 400 `dm_window_blocked`.

```python
# Inbox of the Page: conversations with the customer's name and picture
inbox = client.get_dm_conversations("my-profile", "facebook")

# Text with buttons (up to 3: {"title", "url"} or {"title", "payload"}) and quick replies (up to 13)
client.send_dm("my-profile", "facebook", recipient_id="24680135792468013",
               message="Your order is ready. Anything else?",
               buttons=[{"title": "Track order", "url": "https://example.com/track"}])
client.send_dm("my-profile", "facebook", recipient_id="24680135792468013",
               message="How was it?",
               quick_replies=["Great", {"title": "Not good", "payload": "BAD"}])

# Media: an https url, or upload a file once and reuse its attachment_id
media = client.upload_dm_media("my-profile", "menu.pdf", platform="facebook", type="file")
client.send_dm("my-profile", "facebook", recipient_id="24680135792468013",
               attachments={"type": "file", "attachment_id": media["attachment_id"]})

# Typing indicator / mark as seen
client.send_dm("my-profile", "facebook", recipient_id="24680135792468013",
               sender_action="typing_on")
```

- `message`: up to 2000 characters (640 with `buttons`). `reply_to` quotes a
  message by its id. `sender_action`: `typing_on`, `typing_off` or `mark_seen`.
- `attachments`: `{"type": "image" | "video" | "audio" | "file", "url"
  (https) | "attachment_id"}`; `upload_dm_media(..., platform="facebook")`
  takes files up to 25 MB.
- Facebook accounts connected before Messenger was available must **reconnect
  Facebook once** to grant the Messenger permissions. Until then the DM calls
  raise `UploadPostError` with `error_code` `messenger_reconnect_required`
  (403); the link to do it is in `error.response["reconnect_url"]`.
- New Messenger messages reach your webhook as `dm_received`.

#### WhatsApp DMs

WhatsApp is a messaging channel, not a place to publish: the upload methods
never send to it. Connect the profile's WhatsApp Business number (the connect
page, or `generate_jwt(..., platforms=["whatsapp"])`) and write from it with
`send_dm(user, "whatsapp", ...)`. `recipient_id` is the phone number in
international format. Meta bills the conversations to your WhatsApp Business
Account.

Free text, media and interactive messages only go inside the **24-hour
customer-service window** that opens each time the person writes to you.
Outside it Meta refuses (`meta_error_code` 131047): send an approved template.

```python
# Inside the 24 h window: text with reply buttons
client.send_dm("my-profile", "whatsapp", recipient_id="+34600000000",
               message="Your order is ready. Pick it up today?",
               buttons=[{"id": "yes", "title": "Yes"}, {"id": "later", "title": "Tomorrow"}])

# Outside the window: an approved template
client.send_dm("my-profile", "whatsapp", recipient_id="+34600000000",
               template={"name": "order_ready", "language": "en_US",
                         "components": [{"type": "body",
                                         "parameters": [{"type": "text", "text": "#1042"}]}]})

# Media: upload a local file (or put an https "url" straight in the attachment)
media = client.upload_dm_media("my-profile", "invoice.pdf", platform="whatsapp")
client.send_dm("my-profile", "whatsapp", recipient_id="+34600000000",
               attachments={"type": media["type"], "media_id": media["media_id"],
                            "filename": "invoice.pdf"})

# Mark an inbound message as read and show "typing..." (no DM allowance used)
client.send_dm("my-profile", "whatsapp", recipient_id="+34600000000",
               sender_action="mark_read", message_id="wamid.HBg...", typing=True)
```

Other WhatsApp fields of `send_dm`: `attachments` (up to 10, `{"type": "image" |
"video" | "audio" | "document" | "sticker", "url" | "media_id", "caption"?,
"filename"?}`), `reply_to` (wamid), `location`, `contacts`, `list`, `cta_url`,
`header`, `footer` and `reaction` (`{"message_id", "emoji"}`). Inbound media
arrive with a `media_id`: download them with
`download_dm_media("whatsapp", user, media_id)`.

```python
# Templates (Meta reviews new ones: PENDING, then APPROVED or REJECTED)
client.list_dm_templates("my-profile", status="APPROVED")
client.create_dm_template("my-profile", "order_ready", category="UTILITY",
                          language="en_US", body="Your order {{1}} is ready.",
                          examples=["#1042"])
client.delete_dm_template("my-profile", "order_ready")

# Business profile of the number (file = new profile photo, JPEG/PNG)
client.get_whatsapp_business_profile("my-profile")
client.update_whatsapp_business_profile("my-profile", about="Open 9-18",
                                        websites=["https://example.com"], file="logo.png")

# QR codes / wa.me links that open a chat with a prefilled message
qr = client.create_whatsapp_qr_code("my-profile", "Hi! I want to order")["qr_code"]
client.list_whatsapp_qr_codes("my-profile")
client.delete_whatsapp_qr_code("my-profile", qr["code"])
```

Errors come as `UploadPostError.error_code`: 400 `whatsapp_invalid_request`,
401 `whatsapp_reauth_required` (reconnect the number). Meta's own code is in
`error.response["meta_error_code"]`: 131047 outside the window (send a
template), 131026 undeliverable, 131030 recipient not allowed on a test number.

New DMs (Instagram, WhatsApp and Bluesky) can also reach you as the
opt-in `dm_received` webhook. Bluesky has no push, so Upload-Post checks every
5 minutes.

### AutoDM rules (whole Instagram, Facebook, TikTok, YouTube, Threads or Bluesky account)

A rule answers comments on **every** post and reel of the account (present and
future), plus story replies, story mentions and keyword DMs. Rules never expire
and work only from Meta's real-time notifications.

```python
rule = client.create_autodm_rule(
    profile_username="my-profile",
    reply_message="Here is your free guide!",
    triggers=["comment", "story_reply", "story_mention", "dm_keyword"],
    trigger_keywords=["guide"],            # required for dm_keyword
    buttons=[{"title": "Get the guide", "url": "https://example.com/guide"}],
    per_user_cooldown_hours=24,            # 0-720; never < 24 for story/DM triggers
)["rule"]

for r in client.list_autodm_rules("my-profile")["rules"]:
    print(r["rule_id"], r["status"], r["webhook"]["receiving_events"], r["webhook"].get("hint"))

client.pause_autodm_rule(rule["rule_id"])
client.resume_autodm_rule(rule["rule_id"])
client.delete_autodm_rule(rule["rule_id"])
```

Facebook Pages take `platform="facebook"`: the rule answers each new
top-level comment on any post of the Page with one private Messenger message
(`reply_mode="private_reply"`, the default), a public reply (`"public_reply"`)
or both (`"both"` plus `public_reply_message`). Pass `page_id` (from
`get_facebook_pages`) when the Facebook connection manages several Pages.

```python
client.create_autodm_rule(
    profile_username="my-profile",
    platform="facebook",
    reply_message="Here is your free guide!",
    reply_mode="both",
    public_reply_message="Sent you the link by DM!",
    page_id="1234567890",                  # only if the connection has several Pages
)
```

TikTok, YouTube, Threads and Bluesky take `platform="tiktok"`, `"youtube"`,
`"threads"` or `"bluesky"`. These networks have no comment webhooks, so the
rule reads the account every `monitoring_interval` minutes (default and
minimum 15, YouTube 30, max 1440) and answers each new comment with a public
reply (`comment` trigger and `public_reply` only, no buttons). TikTok, Threads
and Bluesky watch the account's posts of the last 7 days (newest 10); YouTube
reads the newest comment threads of the whole channel. Only comments written
after the rule was created (or resumed) are answered. Reply max length: TikTok
150, YouTube 1,000, Threads 500, Bluesky 300. `reply_messages` adds texts
rotated with `reply_message` (up to 5 in total). TikTok needs a TikTok Business
connection with comment access (`reconnect_required` otherwise); Threads needs
permission to read replies (`threads_read_replies_required`). The rule's
`polling` block shows `last_poll_at`, `next_poll_at` and `last_error`.

```python
client.create_autodm_rule(
    profile_username="my-profile",
    platform="tiktok",
    reply_message="Link in bio!",
    reply_messages=["Check my bio for the link", "The link is in my bio"],
    trigger_keywords=["link"],
    monitoring_interval=30,
)
```

- Up to 10 rules per Instagram account; they do not count towards the
  2-monitors-per-day limit. A post with its own monitor is answered by that
  monitor only.
- Pace: 25 DMs per account every 15 minutes plus the plan's daily DM allowance;
  what does not fit is queued for up to 24 hours.
- Errors: 409 `duplicate_rule` / `rule_limit_reached` /
  `rule_creation_in_progress`, 502 `webhook_subscription_failed` (reconnect
  Instagram), 503 `account_rules_disabled`, 409 `rule_stopped` on resume when
  the account left its profile.

### Audience

Where the analytics methods answer *how did my posts do*, `get_audience()`
answers *who is following me*. One endpoint, one `platform` parameter, like
every other question in the API.

```python
audience = client.get_audience(
    user="my-profile",
    platform="tiktok",
    start_date="2026-07-01",
    end_date="2026-07-30",
)

print(audience["range"])                 # the window actually used
print(audience["audience"]["countries"])  # and "cities", "ages", "genders"
print(audience["activity_by_hour"])       # [{"hour": "14", "followers_online": 1494}, ...]
print(audience["followers_daily"])        # [{"date", "total", "new", "lost"}, ...]
print(audience["profile_actions"])        # bio link, address, email, phone, leads
print(audience["bio_description"])
```

The window is clamped on the server: at most 60 days, and `end_date` always
before today. A wider window is trimmed to what the platform accepts instead of
failing.

Ask for a `benchmark_category` and the same call also returns how the account
compares with the average of that category. The accepted categories come back in
`benchmark_categories` on every response, so a picker needs no second call:

```python
categories = client.get_audience(
    user="my-profile", platform="tiktok"
)["benchmark_categories"]

benchmark = client.get_audience(
    user="my-profile", platform="tiktok",
    benchmark_category="SOFTWARE_AND_APPS",
)["benchmark"]
print(benchmark["average_engagement_rate"], benchmark["average_video_views"])
```

### Suggestions

`get_suggestions()` answers *what is worth posting about*: the hashtags or the
searches a platform suggests around a keyword. One endpoint for both, told apart
by `type`.

```python
hashtags = client.get_suggestions(
    user="my-profile", platform="tiktok", type="hashtags",
    q="pilates", country_code="ES", language="es",
)["hashtags"]
print(hashtags)  # [{"name": ..., "view_count": ...}, ...]

keywords = client.get_suggestions(
    user="my-profile", platform="tiktok", type="keywords", q="pilates",
)["keywords"]
```

Per-post numbers stay in `get_post_analytics()`. On TikTok that response carries
more than the usual counters: `retention` (the curve, second by second),
`impression_sources` (For You, search, profile...), `audience_types` (followers
vs non-followers), `new_followers`, `reach` and the watch times.

Asking a platform a question it cannot answer fails with
`platform_not_supported` and the list of the ones that can.

## Webhooks: configuration, delivery log and redelivery

```python
# Turn the webhook on and opt into the inbound events
client.update_notification_config(
    webhook_url="https://example.com/upload-post",
    webhook_events=["upload_completed", "dm_received", "comment_received"],
    channels={"webhook": True},
)
print(client.get_notification_config()["notifications"]["webhook_secret"])

# Did an event reach my server? (7-day history, newest first)
failed = client.list_webhook_deliveries(status="failed", limit=20, include_payload=True)
for d in failed["deliveries"]:
    print(d["delivery_id"], d["event"], d["attempt_count"], d["last_status_code"], d["last_error"])

# One delivery with its exact payload, and send it again
one = client.get_webhook_delivery(failed["deliveries"][0]["delivery_id"])
again = client.redeliver_webhook(one["delivery"]["delivery_id"])
print(again["delivery"]["delivery_id"], again["delivery"]["redelivery_of"])
```

Webhooks are delivered **at least once**: a timeout, connection error, `5xx`,
`408` or `429` is retried with the same body and the same
`X-Upload-Post-Delivery` id (6 attempts over about 8.5 hours, header
`X-Upload-Post-Attempt` 1-6); other `4xx` answers are final. Deduplicate by
`X-Upload-Post-Delivery`. A redelivery is a new delivery with its own id and
`X-Upload-Post-Redelivery-Of`. Filters of `list_webhook_deliveries`: `event`,
`status` (`pending`, `delivered`, `failed`, `cancelled`), `request_id`,
`job_id`, `profile_username`, `limit` (1-100), `page` (1-50). `redeliver_webhook`
answers 409 `webhook_removed` / `event_unsubscribed` / `blocked_url` when there
is nowhere to send it.

## Phone numbers

Buy a phone number inside Upload-Post and use it for WhatsApp, SMS and calls
([guide](https://docs.upload-post.com/api/phone-numbers)). Paid plans only (a
trial or the Free plan answers `402` `phone_numbers_paid_plan_required` with
`upgrade_url`).

**Price.** There is no single price: it depends on the country and the number
type. The monthly price is our carrier's monthly cost × 1.5, rounded up to the
next whole amount, with a minimum of 3 and a maximum of 30 (a number that
would cost more than 30 is not offered). No setup fee.

| Carrier cost / month | × 1.5 | Monthly price |
| :-- | :-- | :-- |
| $1.00 | $1.50 | 3 (minimum) |
| $2.40 | $3.60 | 4 |
| $7.30 | $10.95 | 11 |
| $19.50 | $29.25 | 30 |
| above $20.00 | over $30 | not offered |

`list_phone_number_countries` gives the real price of each country and type (`monthly_cents`,
`currency`). It is charged on your subscription (prorated now, then each
renewal; annual plans pay 12 months) in the account's billing currency, USD,
EUR or GBP, with the same amount in each ($3 = 3 EUR = 3 GBP); an account
billed in another currency gets `409` `phone_numbers_currency_unsupported`.
Usage (outbound SMS, forwarded minutes, recording, transcription) goes on the
next invoice. Numbers
**cannot call emergency services** (112/911) and make no outbound calls. If
phone numbers are not available for your account yet, `get_phone_numbers_config`
answers `enabled: false` and the other methods `403` `phone_numbers_not_available`.

```python
import uuid

# 1. Can this account buy, and which terms apply?
config = client.get_phone_numbers_config()  # enabled, can_purchase, reason, terms_version, terms_url...

# 2. Pick a number (countries: US, GB, ES, FR, DE, IT, MX, BR; types local, mobile, national)
countries = client.list_phone_number_countries()["countries"]  # per type: monthly_cents, needs_kyc, sms, sms_send
numbers = client.search_available_phone_numbers("ES", number_type="mobile", sms=True)["numbers"]

# 3. Buy it. purchase_intent_id is your idempotency key: repeat it to retry
#    safely, it never charges twice.
end_user = {
    "type": "business",  # or "individual"
    "first_name": "Ana", "last_name": "García", "business_name": "Acme SL",
    "phone": "+34600111222", "email": "ana@example.com",
    "address": {"street_address": "Calle Mayor 1", "locality": "Madrid",
                "postal_code": "28013", "country_code": "ES"},
}
bought = client.purchase_phone_number(
    "my-profile", "ES", "mobile", str(uuid.uuid4()), end_user,
    accept_terms=True,  # no emergency calls, acceptable use: config["terms_url"]
    terms_version=config["terms_version"],  # e.g. "2026-11-28"
    phone_number=numbers[0]["phone_number"],
    immediate_start_consent=True,  # required when end_user["type"] is "individual" (consumers)
)
# 200: status "active". 202:
# - "kyc_required": nothing charged yet, send the documents (below);
# - "pending_regulatory": paid, our carrier is reviewing the documents
#   (phone_number_activated or phone_number_declined webhook);
# - "pending_payment": paid, our carrier is still confirming the order. Within
#   about 15 minutes it ends "active" (phone_number_activated webhook) or
#   "failed" with the charge refunded: poll get_phone_number(number_id).
# Repeating the same purchase_intent_id returns the same number.
```

Consumers (`end_user.type` `individual`) must also send `immediate_start_consent=True`: they ask
to start the service now, within the 14-day withdrawal period (if they withdraw
they pay the days already provided; the right ends once the service has been
fully provided). Without it the API answers `400` `immediate_start_consent_required`
(with `consent_text` and `terms_url`); it is ignored for businesses.

Some countries need identity documents. `get_phone_number_kyc_fields` lists
them; send them with the same fields as the purchase. The client sends the
documents base64-encoded in JSON (PDF, JPG or PNG, up to 10 MB each):

```python
import base64

fields = client.get_phone_number_kyc_fields("DE", number_type="local")["fields"]
# fields["requirements"]: [{"requirement_id", "label", "kind": text|date|address|file, ...}]
with open("id.pdf", "rb") as fh:
    content = base64.b64encode(fh.read()).decode()
client.submit_phone_number_kyc(
    "my-profile", "DE", "local", purchase_intent_id, end_user,
    accept_terms=True, terms_version=config["terms_version"], immediate_start_consent=True,
    values={"req_tax_id": "DE123456789"},                                # text and date requirements
    documents={"req_id_document": {"filename": "id.pdf", "content_base64": content}},  # file requirements
)
# 202 pending_regulatory until approved, or pending_payment as for a purchase.
# Declined: regulatory_declined keeps the payment (see "Fix a declined identity review").
```

SMS, calls and the codes to connect WhatsApp (ids are `pn_...`):

```python
number_id = bought["phone_number"]["id"]

# SMS (US/CA numbers receive SMS but cannot send yet; STOP opt-outs are honoured)
client.send_phone_number_sms(number_id, "+34600999888", "Your order has shipped")
messages = client.list_phone_number_messages(number_id, limit=50)["messages"]

# Calls: forward to a number of the same country, voicemail with transcription
client.update_phone_number_voice(number_id, forward_to="tel:+34600111222",
                                 voicemail_enabled=True, transcription_language="es")
# forward_to="" turns forwarding off (None values are not sent)
calls = client.list_phone_number_calls(number_id)["calls"]  # recording URL valid 1 h, transcript

# WhatsApp: there are no pre-verified numbers. Prepare the number, then in the
# dashboard's WhatsApp connect add it and choose "Phone call" (not SMS):
# Upload-Post answers Meta's call and the code shows up in list_phone_number_codes.
client.prepare_phone_number_whatsapp(number_id, language="en")  # 30-minute window
codes = client.list_phone_number_codes(number_id)["codes"]      # poll every few seconds

# Usage and charges of the month
usage = client.get_phone_numbers_usage()  # currency, lines, totals, total, today, daily_cap
```

Releasing is final: WhatsApp on the number stops working, the carrier may give
the number to someone else later and the monthly charge stops (no proration).
Releasing a number whose identity review was declined cancels the purchase and
refunds it. It needs `confirm=True` (otherwise `400` `confirmation_required`). To keep the
number with another carrier, `get_phone_number_port_out_info` gives what the new
carrier needs.

```python
client.release_phone_number(number_id, confirm=True)
```

Webhooks (opt-in: list them in `webhook_events`): `sms_received` (`message`),
`call_received` and `voicemail_received` (`call`), `phone_number_activated`,
`phone_number_declined`, `phone_number_released` and `phone_number_port_out`
(`number`, plus `reason` or `port_out_status`), `phone_number_kyc_comment` (the
identity reviewer wrote: `number`, `comment`) and `phone_number_kyc_resubmitted`
(corrections sent: `number`, `order`). Every body has `event`,
`platform: "phone"`, `account_id` (the `pn_...` id), `phone_number` and
`profile_username`. Only the account owner can buy, send documents, fix a
declined review, create KYC links, release or port out a number (team members
get `403` `phone_numbers_owner_only`). Terms:
https://docs.upload-post.com/resources/phone-number-terms

### Fix a declined identity review

A declined review does not refund at once: the number goes `regulatory_declined`,
the payment is kept and the monthly charge is paused (nothing renews), and you
get an email and the `phone_number_declined` webhook. Fix it and send it again,
with no second charge. The number shows `declined_at` and `remediation_deadline_at`
(the last day to fix it). If nothing is fixed within 30 days, or you release the
number, the purchase is cancelled and refunded and the number released. Once
approved the number goes `active`: nothing more is charged for the period already
paid; after it, billing resumes (the time to the next renewal is prorated).

```python
declined_id = bought["phone_number"]["id"]  # a regulatory_declined number

# What was declined, what to send again and what the reviewer wrote
fix = client.get_phone_number_kyc_remediation(declined_id)
# fix["requirements"]: [{"requirement_id", "label", "kind", "status", "needs_fix"}], fix["fields"] (same
# shape as get_phone_number_kyc_fields), fix["comments"]: [{"id", "from": reviewer|you, "body", "created_at"}]

# Send ONLY the corrections: values, base64 documents and/or end_user (a new address)
with open("id-new.pdf", "rb") as fh:
    content = base64.b64encode(fh.read()).decode()
resent = client.remediate_phone_number_kyc(
    declined_id,
    documents={"req_id_document": {"filename": "id.pdf", "content_base64": content}},
)
# resent["status"]: "pending_regulatory" again (phone_number_kyc_resubmitted webhook).
# If the number is gone the API answers 409 phone_number_unavailable with keeps_payment: true:
# call it again with phone_number= another available number of the same country and
# type at no higher price (a dearer one answers 409 phone_numbers_type_not_offered).
# 409 phone_number_remediation_in_progress (another correction is being sent) or 503
# phone_numbers_capacity (a new carrier order is not possible right now): the payment is
# kept, try again later. order "order_unknown": resolved automatically, no second order.

# Answer the reviewer (text up to 2000 characters, optional PDF/JPG/PNG attachments up to 10 MB)
client.reply_phone_number_kyc_reviewer(declined_id, "The new ID is attached.")
```

### Let your customers verify their identity with a link

When the number is for one of your customers, create a link instead of
collecting their documents yourself. The link opens a white-label page (your
`branding`, no login, single use, valid 7 days) where your customer fills in
the identity details and documents and accepts the phone-number terms. The
purchase is billed to **your** account: a paid plan is checked when the link is
created and again when the page is submitted (`402`
`phone_numbers_paid_plan_required`). After submitting, the page sends your
customer to `redirect_url?kyc=submitted&country=XX`, and the number follows the
normal identity review (webhooks as above). At most 20 active links (`409`
`phone_kyc_links_limit`). Step by step: [shareable KYC links guide](https://docs.upload-post.com/guides/phone-number-kyc-link).

```python
link = client.create_phone_number_kyc_link(
    "client-a", "ES", "local",
    "https://example.com/phone-done",  # redirect_url, https only
    branding={"company_name": "Acme", "logo_url": "https://example.com/logo.png", "brand_color": "#4F46E5"},
    language="es",                     # en, es or pt-BR
    # phone_number="+34911234567",     # optional: a number from search_available_phone_numbers
)
# {"id": "kl_...", "url": "https://app.upload-post.com/phone-kyc/...", "expires_at": ...}: send url to your customer.

# Status of each link (active, used, expired, revoked) and the number it bought (number_id)
links = client.list_phone_number_kyc_links()["links"]

# Stop a link at once (the page answers 410). A used link answers 409 phone_kyc_link_used:
# release the number instead.
client.revoke_phone_number_kyc_link(link["id"])
```

## TikTok Ads

Run TikTok ads on your own TikTok ad account
([guide](https://docs.upload-post.com/api/tiktok-ads)). TikTok charges the ad
spend to that ad account; Upload-Post never does. Everything is created
**paused** unless you send `status="active"`.

Connect the ad account once with `start_tiktok_ads_connection()` (open the
returned `authorize_url` in a browser; the Upload-Post dashboard finishes it).
With several ad accounts, pick one per call with `advertiser_id=`, or send
`profile_username=` to use only the account linked to that profile.

**Boost a post** of the TikTok account linked to the ad account in one call
(campaign + ad group + Spark Ad):

```python
identities = client.list_tiktok_ads_identities(profile_username="my-profile")["identities"]
identity_id = identities[0]["identity_id"]
posts = client.list_tiktok_spark_posts(profile_username="my-profile", identity_id=identity_id)["posts"]

boost = client.boost_tiktok_post(
    "reach",                                  # reach | video_views | traffic | followers
    {"amount": 20, "type": "daily"},          # TikTok's minimum is about 20 EUR a day per ad group
    {"countries": ["ES"], "age_min": 18, "age_max": 44},
    profile_username="my-profile",
    identity_id=identity_id,
    post_id=posts[0]["item_id"],
    pause_all_levels=True,                    # campaign, ad group and ad all paused
    idempotency_key="boost-summer-001",
)

# Start it: with pause_all_levels resume the three; without it, the campaign alone.
client.resume_tiktok_ad(boost["ad_id"], profile_username="my-profile")
client.resume_tiktok_adgroup(boost["adgroup_id"], profile_username="my-profile")
client.resume_tiktok_campaign(boost["campaign_id"], profile_username="my-profile")

report = client.get_tiktok_campaign_insights(boost["campaign_id"], profile_username="my-profile", breakdown="day")
```

Step by step: `create_tiktok_campaign`, `create_tiktok_adgroup` (budget,
schedule, targeting) and `create_tiktok_ad` (`identity_id` + `post_id`, optional
`landing_page_url` and `call_to_action`). Edit with `update_tiktok_campaign`,
`update_tiktok_ad_group` and `update_tiktok_ad`; `pause_*`, `resume_*` and
`delete_*` (`confirm=True`) per level. TikTok's rules the API reports: a
`call_to_action` needs a `landing_page_url` (`tiktok_ads_cta_needs_landing_page`),
`VIEW_PROFILE` only with the `followers` goal, the text of an ad made from a post
is its caption (`tiktok_ads_spark_text_fixed`), a campaign without its own budget
is edited through its ad groups (`campaign_without_budget`), and without an age
range only people aged 18 and over see the ad. Every method is listed under
"TikTok Ads" in [Everything else in the API](#everything-else-in-the-api).

**Any other TikTok Marketing API endpoint** goes through
`tiktok_ads_api(method, endpoint, ...)`: `endpoint` is TikTok's path without
`/open_api/v1.3/`, and the parameters are TikTok's own names, unchanged (GET
`params`, POST `body`, `files` for uploads). Upload-Post fills in the ad account
and answers `{"success", "data", "request_id", "warnings"?}` with TikTok's
`data` as is. `list_tiktok_ads_operations(area=..., q=...)` lists every accepted
operation with its required parameters and a link to TikTok's documentation.

```python
report = client.tiktok_ads_api("GET", "report/integrated/get", advertiser_id="7000000000000000001", params={
    "report_type": "BASIC", "data_level": "AUCTION_CAMPAIGN", "dimensions": ["campaign_id", "stat_time_day"],
    "metrics": ["spend", "impressions"], "start_date": "2026-12-01", "end_date": "2026-12-07",
})

# Created paused: no status means TikTok's DISABLE.
client.tiktok_ads_api("POST", "campaign/create", body={
    "campaign_name": "Winter", "objective_type": "TRAFFIC", "budget_mode": "BUDGET_MODE_INFINITE",
}, idempotency_key="winter-001")
```

Deletes and irreversible changes need `confirm=True`. Operations that move or
commit money also need `confirm=True` and may not be available for your account
(`tiktok_ads_spend_ops_disabled`). Operations the ad account has not authorized
answer `tiktok_ads_permission_denied`; `get_tiktok_ads_capabilities()` lists
what needs the ad account to be reconnected (`reconnect_required_for`).

## Pinterest Ads

Run Pinterest ads on your own Pinterest ad account
([guide](https://docs.upload-post.com/api/pinterest-ads)). Pinterest charges the
ad spend to that ad account; Upload-Post never does. Everything is created
**paused** unless an item sets `status="ACTIVE"`. Money is in micro-currency of
the ad account (1 EUR = 1000000).

Connect the ad account once with `start_pinterest_ads_connection()` (open the
returned `authorize_url` in a browser; the Upload-Post dashboard finishes it).
Connecting ads does not change the profile's Pinterest publishing connection.
With several ad accounts, pick one per call with `ad_account_id=`, or send
`profile_username=` to use only the account linked to that profile.

```python
account = {"ad_account_id": "549755885175"}

campaign = client.create_pinterest_campaigns(
    **account, name="Spring sale", objective_type="AWARENESS",
    daily_spend_cap=25000000,                 # 25 EUR a day; then ad groups carry no budget
)["items"][0]
ad_group = client.create_pinterest_ad_groups(
    **account, campaign_id=campaign["id"], name="Spain", billable_event="IMPRESSION",
    targeting_spec={"GEO": ["ES"]},
)["items"][0]
pins = client.list_pinterest_ads_pins(**account)["items"]
created = client.create_pinterest_ads(
    **account, ad_group_id=ad_group["id"], pin_id=pins[0]["id"], creative_type="REGULAR",  # VIDEO for a video Pin
)

# Start it: the ad, its ad group and its campaign must all be ACTIVE.
client.resume_pinterest_campaign(campaign["id"], **account)

report = client.get_pinterest_ads_insights(**account, level="campaign", ids=campaign["id"], granularity="DAY")
```

`create_pinterest_*` take one object or `items` (up to 30); Pinterest refuses
some items with a reason, listed in `errors`. Edit with
`update_pinterest_campaign`, `update_pinterest_ad_group` and
`update_pinterest_ad` (the status only changes if you send it); `pause_*`,
`resume_*` (can start spending right away) and `archive_*` (cannot be undone)
per level. Lists take Pinterest's filters (`entity_statuses`, `campaign_ids`,
`ad_group_ids`, `ad_ids`, `page_size`, `bookmark`).

Everything else of Pinterest API v5 for ads (audiences, customer lists,
keywords, conversion tags, targeting values, reports...) goes through the
gateway: `describe_pinterest_ads_api()` lists the operations, and
`get_pinterest_ads_api`, `post_pinterest_ads_api`, `patch_pinterest_ads_api` and
`delete_pinterest_ads_api` (`confirm=True`) call them with `endpoint` = the
Pinterest path without `ad_accounts/{ad_account_id}/` and Pinterest's own query
parameters and body fields. A body that is a list goes through the
`create_pinterest_*` / `update_pinterest_*` methods. Operations still in beta at
Pinterest answer `503`. Every method is listed under "Pinterest Ads" in
[Everything else in the API](#everything-else-in-the-api).

## X Ads

Run X (Twitter) ads on your own X ad account
([guide](https://docs.upload-post.com/api/x-ads)). X charges the ad spend to the
payment method of that ad account; Upload-Post never does. Everything is created
**paused** unless you send `status="ACTIVE"`. Money is a whole number of micros
of the ad account's currency (`5500000` is 5.50), and every id is a string,
post ids included.

Connect the ad account once with `start_x_ads_connection()` (open the returned
`authorize_url` in a browser; the Upload-Post dashboard finishes it). Ads and
publishing share one X authorization per X user: your profiles keep publishing,
but if that X user is also connected in another Upload-Post account, X has to be
reconnected there. With several ad accounts, pick one per call with `account_id=`,
or send `profile_username=` to use only the account linked to that profile.

The shortest way is to boost a post that is already on X:

```python
x_ads = {"account_id": "18ce54abc1d"}

madrid = client.list_x_ads_targeting_options("locations", q="Madrid", location_type="CITIES", **x_ads)["options"][0]
boost = client.boost_x_post(
    **x_ads, post_id="1990000000000000001", name="Launch post",
    daily_budget_amount_local_micro=10000000,     # 10.00 a day
    total_budget_amount_local_micro=50000000,     # optional cap
    end_time="2027-01-08T00:00:00Z",
    targeting=[{"targeting_type": "LOCATION", "targeting_value": madrid["targeting_value"]}],
)

# Start it: the line item and its campaign must both be ACTIVE.
client.resume_x_ads_line_item(boost["line_item_id"], **x_ads)
client.resume_x_ads_campaign(boost["campaign_id"], **x_ads)

report = client.get_x_ads_insights(**x_ads, entity="CAMPAIGN", entity_ids=boost["campaign_id"], granularity="DAY")
```

Or build it yourself, campaign → line item → targeting → promoted post:

```python
campaign = client.create_x_ads_campaign("Spring sale", total_budget_amount_local_micro=100000000, **x_ads)
line_item = client.create_x_ads_line_item(
    **x_ads, campaign_id=campaign["campaign_id"], objective="ENGAGEMENTS", product_type="PROMOTED_TWEETS",
    placements=["ALL_ON_TWITTER"], daily_budget_amount_local_micro=10000000,
    start_time="2027-01-01T00:00:00Z", end_time="2027-01-08T00:00:00Z",
)
client.add_x_ads_targeting(line_item["line_item_id"], criteria=[{"targeting_type": "LANGUAGE", "targeting_value": "en"}], **x_ads)
client.create_x_ads_promoted_posts(line_item["line_item_id"], post_id="1990000000000000001", **x_ads)
```

- **Budgets:** a campaign takes no daily budget, only an optional total cap; the
  daily budget is required on every line item.
- **Objective:** all the line items of a campaign share the same one.
- **Targeting:** without it X serves the ad **worldwide**. Add it before you resume.
- **Edit:** `update_x_ads_campaign` and `update_x_ads_line_item` change only the
  fields you send. `None` is not sent; `upload_post.NULL` empties an optional
  field: `client.update_x_ads_campaign(campaign_id, total_budget_amount_local_micro=NULL)`.
- **Delete:** every `delete_x_ads_*` needs `confirm=True` and X cannot undo it.
  `disconnect_x_ads_account` leaves the campaigns running on X: pause them first.
- **Never repeat a write on your own:** the SDK sends each one once. If the
  `UploadPostError` has `error_code == "write_outcome_unknown"`, the change may be
  applied: check X Ads Manager. A boost that stops half way lists what it created
  in `e.response["details"]["created"]`. With `idempotency_key` (creates, edits,
  pause and resume), a second request with the same key within 10 minutes answers
  `409` `duplicate_request` instead of repeating the change.

`create_x_ads_audience` and `update_x_ads_audience_users` (up to 2500 users per
call, hashed by Upload-Post before they reach X) reach your own customers, and
`list_x_ads_lead_forms` reads your lead forms. Every method is listed under
"X Ads" in [Everything else in the API](#everything-else-in-the-api).

## LinkedIn Ads

Run LinkedIn ads on your own LinkedIn ad account
([guide](https://docs.upload-post.com/api/linkedin-ads)). LinkedIn charges the ad
spend to the payment method of that ad account; Upload-Post never does. Everything
is created as a **draft** unless you send another status. Money is an amount in the
ad account's currency.

Connect the ad account once with `start_linkedin_ads_connection()` (open the
returned `authorize_url` in a browser; the Upload-Post dashboard finishes it). It is
a sign-in of its own: connecting or disconnecting it never touches the LinkedIn
connection your profiles publish with. With several ad accounts, pick one per call
with `account_id=`, or send `profile_username=` to use only the account linked to
that profile.

The shortest way is to boost a post of one of your Pages:

```python
li_ads = {"account_id": "512345678"}

page = client.list_linkedin_ads_pages(**li_ads)["pages"][0]
post = client.list_linkedin_ads_page_posts(page["organization_id"], **li_ads)["posts"][0]
madrid = client.search_linkedin_ads_targeting_entities("locations", query="Madrid", **li_ads)["entities"][0]
targeting = {"include": {"and": [{"or": {"urn:li:adTargetingFacet:locations": [madrid["urn"]]}}]}}

boost = client.boost_linkedin_ads_post(
    **li_ads, post_urn=post["id"], name="Launch post",
    daily_budget=50, unit_cost=8,                 # in the ad account's currency
    targeting_criteria=targeting, political_intent="NOT_POLITICAL",
)

# Start it: the campaign group, the campaign and the creative must all be ACTIVE.
client.resume_linkedin_ads_campaign_group(boost["campaign_group_id"], **li_ads)
client.resume_linkedin_ads_creative(boost["creative_id"], **li_ads)
client.resume_linkedin_ads_campaign(boost["campaign_id"], **li_ads)

report = client.get_linkedin_ads_insights(**li_ads, level="campaign", ids=boost["campaign_id"], granularity="daily")
```

Or build it yourself, campaign group → campaign → creative. These bodies use
**LinkedIn's own field names** (`runSchedule`, `costType`, `targetingCriteria`...),
sent exactly as you write them:

```python
import time

now = int(time.time() * 1000)
usd = lambda amount: {"amount": str(amount), "currencyCode": "USD"}
group = client.create_linkedin_ads_campaign_group("Spring", runSchedule={"start": now}, **li_ads)
campaign = client.create_linkedin_ads_campaign(
    **li_ads, campaign_group_id=group["campaign_group_id"], name="Spring posts",
    type="SPONSORED_UPDATES", objectiveType="ENGAGEMENT", costType="CPM", unitCost=usd(8), dailyBudget=usd(50),
    runSchedule={"start": now}, locale={"country": "US", "language": "en"},
    targetingCriteria=targeting, offsiteDeliveryEnabled=False, politicalIntent="NOT_POLITICAL",
)
client.create_linkedin_ads_creative("Launch post", content={"reference": post["id"]}, campaign_id=campaign["campaign_id"], **li_ads)
```

Read the leads of your lead forms, and send conversions back to LinkedIn:

```python
leads = client.list_linkedin_ads_leads(**li_ads, form_id="901", since="2027-01-01T00:00:00Z")["leads"]

rule = client.create_linkedin_ads_conversion("Purchase", type="PURCHASE", auto_association="ALL_CAMPAIGNS", **li_ads)
client.send_linkedin_ads_conversion_events(rule["conversion_id"], events=[
    {"happened_at": now, "email": "ana@example.com", "value": 49.9, "currency": "EUR", "event_id": "order-1"},
], **li_ads)
```

- **Ids:** campaign groups, campaigns and creatives all take theirs as `object_id`.
- **Audience size:** LinkedIn only serves 300 members or more. Check it with
  `count_linkedin_ads_audience`.
- **Objectives:** `BRAND_AWARENESS`, `ENGAGEMENT`, `WEBSITE_VISIT`, `VIDEO_VIEW`,
  `WEBSITE_CONVERSION` and `LEAD_GENERATION`. A boost with `LEAD_GENERATION` also needs
  `leadgen_call_to_action={"destination": "urn:li:adForm:<form_id>", "label": "SIGN_UP"}`.
- **Bid:** `get_linkedin_ads_budget_pricing` suggests one in the ad account's currency. With
  an automatic bid (`optimizationTargetType` or, in a boost, `optimization_target_type`:
  `MAX_CLICK`, `MAX_IMPRESSION`...) leave the bid out.
- **Political ads:** `politicalIntent` / `political_intent` (`POLITICAL` or
  `NOT_POLITICAL`) is a legal declaration that you make as the advertiser. LinkedIn
  does not accept political ads aimed at the EU.
- **Ads-only posts:** `create_linkedin_ads_post` publishes `commentary` as you write it.
  Do not escape anything; hashtags work.
- **Edit:** `update_linkedin_ads_*` change only the fields you send. `None` is not sent;
  in a campaign group, a campaign or a creative, `upload_post.NULL` removes a field:
  `client.update_linkedin_ads_campaign(campaign_id, totalBudget=NULL)`.
- **Stop:** pausing the campaign stops its ads. An ad in review cannot be paused.
- **Delete:** `delete_linkedin_ads_*` and `remove_linkedin_ads_account_user` need
  `confirm=True`. A draft is deleted; anything else goes to `PENDING_DELETION`.
  `disconnect_linkedin_ads_account` leaves the campaigns running on LinkedIn: pause
  them first. If it was the default ad account and several remain, there is no default
  until you choose one.
- **Leads and conversions** need their LinkedIn permissions on the connection. If
  they answer `403` `linkedin_ads_scope_missing`, connect the ad account again.
- **Leads:** `form_id` reads the current version of the form unless you send
  `form_version`. The leads of events, Page forms and product pages (`lead_type`)
  belong to a Page: send `organization_id`.
- **Conversion events:** at most 90 days old. Each one needs `email`, `sha256_email`,
  `user_ids`, `external_ids`, or `first_name` with `last_name`. `currency` is the ad
  account's by default.
- **Personal data:** Upload-Post hashes the emails of conversion events before they
  reach LinkedIn, and stores neither the events nor the leads.
- **Never repeat a write on your own:** the SDK sends each one once. If the
  `UploadPostError` has `error_code == "write_outcome_unknown"`, the change may be
  applied: check LinkedIn Campaign Manager. A boost that LinkedIn rejects half way
  deletes its drafts; what is left on LinkedIn is in
  `e.response["details"]["created"]`. With `idempotency_key`, where the method takes
  it, a second request with the same key within 10 minutes answers `409`
  `duplicate_request` instead of repeating the change.

Every method is listed under "LinkedIn Ads" in
[Everything else in the API](#everything-else-in-the-api).

## Team members (acting on the owner's account)

```python
client = UploadPostClient("MEMBER_API_KEY", act_as_user="owner@example.com")
client.list_users()  # the owner's profiles
```

Every request carries `X-Act-As-User`. If the owner's current plan no longer
covers your seat (the last invited members are suspended after a downgrade,
never removed), requests fail with `status_code` 403 and `error_code`
`"TEAM_SEAT_SUSPENDED"`; access comes back by itself when the owner upgrades or
frees a seat.

`list_team_members()` (owner) and `list_shared_accounts()` (member) show who is
on the team and `suspended` / `suspended_reason`. Profile webhooks:
`get_profile_webhook`, `set_profile_webhook`, `delete_profile_webhook`; also
`delete_notification_webhook()` and `rotate_webhook_secret()`.

### Roles and post approvals (not generally available yet)

Team roles (admin, editor, contributor, viewer) and the approval queue are
**not generally available yet**: while they are switched off the approval
methods answer HTTP 503 (`post_approvals_disabled`) and every member acts as an
Admin. The owner invites members and sets their role and profiles in the
dashboard; that is not done with the API key. With the API you can read them:
`get_team_roles()` (roles and your own), `list_team_members()` and
`list_shared_accounts()` (each entry adds `role` and `profiles`, `None` = every
profile) and `list_team_audit()` (owner and Admins).

When an Editor uploads, the post is **not** published or scheduled: the upload
answers HTTP 202 with `pending_approval: True`, `approval_id`,
`approval_status: "pending_approval"` and `job_id: None` (a Contributor gets
`approval_status: "draft"`). A reviewer (owner or Admin) decides:

```python
items = client.list_post_approvals(status="pending_approval")["items"]
counts = client.list_post_approvals(count_only=True)  # {"counts": {...}, "total": n}

item = client.get_post_approval(items[0]["approval_id"])["item"]
# version is required: the item["version"] you reviewed (409 approval_version_changed otherwise)
client.approve_post_approval(item["approval_id"], version=item["version"])
# or: comment is required to reject
client.reject_post_approval(item["approval_id"], comment="Fix the caption")
```

`edit_post_approval()` and `withdraw_post_approval()` change or withdraw an
open item. The end client of a white-label profile can decide too: generate the
profile JWT with `generate_jwt(username, client_approval=True)` and call
`list_client_post_approvals(token)`, `approve_client_post_approval(token,
approval_id, version)` or `reject_client_post_approval(token, approval_id,
comment)` with that JWT instead of the API key.

## Post actions, best times, queue, Telegram, Bluesky and Google Business

Editing and reposting published posts, the best time to post, the queue, and
the management endpoints of Telegram, Bluesky and Google Business are plain
methods: the required arguments are positional and **every other keyword is
sent to the API with its API name**, nothing is dropped. A file field (`file`,
`photo`, `animation`, `sticker`, `avatar`, `banner`, `telegram_media`...) given
as a local path, `bytes` or an open file turns the request into
`multipart/form-data`; URLs and Telegram `file_id`s stay strings. Each method
links to its page in the API docs for the full list of fields.

```python
# Best hours to post on Instagram, and a queue that fills them by itself
best = client.get_best_times("my-profile", "instagram", top=3)
client.update_queue_settings("my-profile", slots="auto", auto_slots_count=3,
                             auto_platforms=["instagram", "tiktok"])

# Telegram: pin a post, copy it to another chat, delete every message of an album
client.edit_post("my-profile", "telegram", "42", action="pin")
client.repost_post("my-profile", "telegram", "42", mode="copy", target_chat_id="@other_channel")
client.unpublish_post("my-profile", "telegram", "42", delete_all_messages=True)

# Telegram chat management
client.create_telegram_invite_link("my-profile", name="Newsletter", creates_join_request=True)
client.update_telegram_chat_info("my-profile", photo="logo.jpg")   # multipart

# Bluesky: bookmark a post, read notifications, save a draft
client.post_action("my-profile", "bluesky", "bookmark", post_id="at://did:plc:.../app.bsky.feed.post/3l...")
notifications = client.get_bluesky_notifications("my-profile", limit=20)
client.create_bluesky_draft("my-profile", posts=[{"text": "Coming soon"}])

# Google Business: reviews, gallery, daily metrics, strict location edits
reviews = client.list_google_business_reviews("my-shop", page_size=20)["reviews"]
client.reply_to_google_business_review("my-shop", "Thank you!", review_name=reviews[0]["name"])
client.upload_google_business_media("my-shop", file="dining-room.jpg", category="INTERIOR")
client.get_google_business_performance("my-shop", metrics=["call_clicks", "website_clicks"],
                                       start_date="2026-10-01", end_date="2026-10-31")
client.update_google_business_location_info("my-shop", edit_mode="strict", dry_run=True,
                                            phone="+34 900 000 000")
```

Telegram analytics come from `get_analytics("my-profile", platforms=["telegram"])`
(subscribers or members, reactions, boosts), and Telegram DMs from your own bot
go through `send_dm(platform="telegram", ...)`.

### Posts: edit, repost, actions

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`edit_post`](https://docs.upload-post.com/api/edit-post) | `POST /api/uploadposts/posts/edit` | Edit a published post (Facebook, LinkedIn, X, Google Business, Telegram: text, buttons, pin/unpin, stop a poll, live location, replace the media). |
| [`repost_post`](https://docs.upload-post.com/api/repost) | `POST /api/uploadposts/posts/repost` | Repost / reshare a post (LinkedIn, X, Threads; Telegram forward or copy with `mode`, `post_ids`, `all_messages`). |
| [`post_action`](https://docs.upload-post.com/api/bluesky-post-actions) | `POST /api/uploadposts/posts/action` | Act on a published post: Telegram reactions and forward/copy; Bluesky bookmark/unbookmark, pin/unpin, reply and quote settings, detach/reattach quotes. |
| [`save_post`](https://docs.upload-post.com/api/save-pin) | `POST /api/uploadposts/posts/save` | Save a post: a Pinterest Pin to a board, or a Bluesky bookmark (`platform: "bluesky"`). |

### Best time to post and queue

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_best_times`](https://docs.upload-post.com/api/best-times) | `GET /api/uploadposts/best-times` | Best hours to publish for a connected account, with `source` and `confidence` (`timezone`, `top`, `refresh`, `page_urn`, `facebook_page_id`). |
| [`get_queue_settings`](https://docs.upload-post.com/api/queue-system) | `GET /api/uploadposts/queue/settings` | Queue settings, including `slots_mode`, `auto_slots` and `effective_slots`. |
| [`update_queue_settings`](https://docs.upload-post.com/api/queue-system) | `POST /api/uploadposts/queue/settings` | Update the queue. `slots: "auto"` (or `slots_mode: "auto"`) fills the best hours automatically (`auto_slots_count`, `auto_platforms`, `refresh`); a `slots` array switches back to fixed slots. |
| [`get_queue_preview`](https://docs.upload-post.com/api/queue-system) | `GET /api/uploadposts/queue/preview` | Upcoming queue slots and what is scheduled in each (`count`, max 50). |
| [`get_next_queue_slot`](https://docs.upload-post.com/api/queue-system) | `GET /api/uploadposts/queue/next-slot` | Next free queue slot. |
| [`mark_queue_slot_full`](https://docs.upload-post.com/api/queue-system) | `POST /api/uploadposts/queue/slot-full` | Mark a queue slot (ISO 8601, UTC) as full. |
| [`unmark_queue_slot_full`](https://docs.upload-post.com/api/queue-system) | `DELETE /api/uploadposts/queue/slot-full` | Unmark a queue slot marked as full. |

### Telegram: chat, members and invite links

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_telegram_chat_info`](https://docs.upload-post.com/api/telegram-chat-insights) | `GET /api/uploadposts/telegram/chat-info` | Chat details, subscribers/members and administrators (`include_administrators`, `return_bots`). |
| [`update_telegram_chat_info`](https://docs.upload-post.com/api/telegram-chat) | `PATCH /api/uploadposts/telegram/chat-info` | Change the chat title, description, photo (file or `photo_url`), permissions, slow mode, sticker set... |
| [`get_telegram_boosts`](https://docs.upload-post.com/api/telegram-chat-insights) | `GET /api/uploadposts/telegram/boosts` | Boosts of the chat (with `user_id`: that user's boosts). |
| [`get_telegram_member`](https://docs.upload-post.com/api/telegram-chat) | `GET /api/uploadposts/telegram/members` | Read one member (`user_id`) or list the administrators. |
| [`moderate_telegram_member`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/members` | Ban, unban, restrict, promote or give a custom title to a member (`action`). |
| [`create_telegram_invite_link`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/invite-links` | Create an invite link (name, expiry, member limit, join requests, subscription). |
| [`edit_telegram_invite_link`](https://docs.upload-post.com/api/telegram-chat) | `PATCH /api/uploadposts/telegram/invite-links` | Edit an invite link. |
| [`revoke_telegram_invite_link`](https://docs.upload-post.com/api/telegram-chat) | `DELETE /api/uploadposts/telegram/invite-links` | Revoke an invite link. |
| [`create_telegram_primary_invite_link`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/invite-links/primary` | Generate a new primary invite link (the previous one stops working). |
| [`answer_telegram_join_request`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/join-requests` | Approve or decline a request to join the chat. |
| [`get_telegram_topic_icons`](https://docs.upload-post.com/api/telegram-chat) | `GET /api/uploadposts/telegram/topics/icons` | Custom emoji that can be used as forum topic icons. |
| [`create_telegram_topic`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/topics` | Create a forum topic. |
| [`edit_telegram_topic`](https://docs.upload-post.com/api/telegram-chat) | `PATCH /api/uploadposts/telegram/topics` | Edit, close, reopen, hide, unhide or unpin a forum topic. |
| [`delete_telegram_topic`](https://docs.upload-post.com/api/telegram-chat) | `DELETE /api/uploadposts/telegram/topics` | Delete a forum topic. |
| [`unpin_all_telegram_messages`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/unpin-all` | Unpin every message of the chat (or of a topic). |
| [`leave_telegram_chat`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/leave` | Make the bot leave the connected chat. |
| [`answer_telegram_suggested_post`](https://docs.upload-post.com/api/telegram-chat) | `POST /api/uploadposts/telegram/suggested-posts` | Approve or decline a suggested post in a channel direct messages chat. |
| [`get_telegram_user_personal_chat_messages`](https://docs.upload-post.com/api/telegram-chat) | `GET /api/uploadposts/telegram/users/{user_id}/personal-chat-messages` | Last messages of a user's personal channel. |
| [`get_telegram_user_profile_audios`](https://docs.upload-post.com/api/telegram-chat) | `GET /api/uploadposts/telegram/users/{user_id}/profile-audios` | Profile audios of a Telegram user. |
| [`get_telegram_share_theme_backdrops`](https://docs.upload-post.com/api/telegram-chat) | `GET /api/uploadposts/telegram/share-theme-backdrops` | Backdrops available for the Telegram share screen theme. |
| [`get_telegram_updates_status`](https://docs.upload-post.com/api/telegram-inbox) | `GET /api/uploadposts/telegram/updates` | Whether update receiving is on for the bot. |

### Telegram: bot profile, commands and stickers

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_telegram_bot_profile`](https://docs.upload-post.com/api/telegram-bot-profile) | `GET /api/uploadposts/telegram/bot-profile` | Bot name, descriptions, photo, menu button and default administrator rights. |
| [`update_telegram_bot_profile`](https://docs.upload-post.com/api/telegram-bot-profile) | `PATCH /api/uploadposts/telegram/bot-profile` | Change the bot profile (`photo`/`animation` as file or URL, `menu_button`, `default_administrator_rights`...). |
| [`get_telegram_bot_commands`](https://docs.upload-post.com/api/telegram-bot-profile) | `GET /api/uploadposts/telegram/bot-commands` | Bot commands for a scope and language. |
| [`set_telegram_bot_commands`](https://docs.upload-post.com/api/telegram-bot-profile) | `POST /api/uploadposts/telegram/bot-commands` | Set the bot commands (`commands`, `scope`, `language_code`). |
| [`delete_telegram_bot_commands`](https://docs.upload-post.com/api/telegram-bot-profile) | `DELETE /api/uploadposts/telegram/bot-commands` | Delete the bot commands of a scope and language. |
| [`get_telegram_sticker_set`](https://docs.upload-post.com/api/telegram-stickers) | `GET /api/uploadposts/telegram/sticker-sets` | Read a sticker set (`name`) or custom emoji stickers. |
| [`create_telegram_sticker_set`](https://docs.upload-post.com/api/telegram-stickers) | `POST /api/uploadposts/telegram/sticker-sets` | Create a sticker set. |
| [`edit_telegram_sticker_set`](https://docs.upload-post.com/api/telegram-stickers) | `PATCH /api/uploadposts/telegram/sticker-sets` | Edit a sticker set (add, replace, reorder stickers, title, thumbnail, emoji, keywords...). |
| [`delete_telegram_sticker_set`](https://docs.upload-post.com/api/telegram-stickers) | `DELETE /api/uploadposts/telegram/sticker-sets` | Delete a sticker set, or a sticker from it. |
| [`upload_telegram_sticker_file`](https://docs.upload-post.com/api/telegram-stickers) | `POST /api/uploadposts/telegram/sticker-sets/upload` | Upload a sticker file (`sticker` file or `sticker_url`, `sticker_format`, `owner_user_id`); returns its `file_id`. |

### Telegram: Stars, invoices and gifts

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_telegram_stars`](https://docs.upload-post.com/api/telegram-chat-insights) | `GET /api/uploadposts/telegram/stars` | The bot's Telegram Stars balance. |
| [`get_telegram_star_transactions`](https://docs.upload-post.com/api/telegram-chat-insights) | `GET /api/uploadposts/telegram/stars/transactions` | The bot's Telegram Stars transactions (`offset`, `limit`). |
| [`send_telegram_invoice`](https://docs.upload-post.com/api/telegram-payments) | `POST /api/uploadposts/telegram/invoices` | Send an invoice to the connected chat or to `chat_id` (payments go to your bot). |
| [`create_telegram_invoice_link`](https://docs.upload-post.com/api/telegram-payments) | `POST /api/uploadposts/telegram/invoice-links` | Create an invoice link. |
| [`refund_telegram_star_payment`](https://docs.upload-post.com/api/telegram-payments) | `POST /api/uploadposts/telegram/stars/refund` | Refund a Telegram Stars payment (`user_id`, `telegram_payment_charge_id`). |
| [`edit_telegram_star_subscription`](https://docs.upload-post.com/api/telegram-payments) | `POST /api/uploadposts/telegram/stars/subscription` | Cancel or re-enable a user's Stars subscription. |
| [`get_telegram_available_gifts`](https://docs.upload-post.com/api/telegram-payments) | `GET /api/uploadposts/telegram/gifts` | Gifts the bot can send. |
| [`get_telegram_owned_gifts`](https://docs.upload-post.com/api/telegram-payments) | `GET /api/uploadposts/telegram/gifts/owned` | Gifts owned by a user or a chat. |
| [`get_telegram_unique_gift`](https://docs.upload-post.com/api/telegram-payments) | `GET /api/uploadposts/telegram/gifts/unique` | A unique gift by name. |
| [`get_telegram_unanswered_payments`](https://docs.upload-post.com/api/telegram-payments) | `GET /api/uploadposts/telegram/payments/unanswered` | Payment queries that were not answered in time. |

### Bluesky: reads

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_post_engagement`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/post-engagement` | Who liked, reposted or quoted a post (`type`: likes, reposts, quotes; `limit`, `cursor`). |
| [`get_bluesky_profiles`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/profile` | One or several Bluesky profiles (`actor`: handles or DIDs, comma separated, up to 25; without it, the connected account). |
| [`search_bluesky_posts`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/search/posts` | Search Bluesky posts (`sort`, `since`, `until`, `author`, `lang`, `tag`, `limit`, `cursor`...). |
| [`search_bluesky_actors`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/search/actors` | Search Bluesky accounts. |
| [`get_bluesky_followers`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/followers` | Followers of an account (`actor`, or the connected one with `user`; `known=true` for followers you follow). |
| [`get_bluesky_follows`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/follows` | Accounts an account follows. |
| [`bluesky_xrpc`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/xrpc/{nsid}` | Read-only gateway to an allow-listed public Bluesky XRPC method (e.g. `app.bsky.feed.getAuthorFeed`); returns Bluesky's answer untouched. |
| [`get_bluesky_labels`](https://docs.upload-post.com/api/bluesky-reads) | `GET /api/uploadposts/bluesky/labels` | Moderation labels on the account and its posts. |

### Bluesky: notifications

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_bluesky_notifications`](https://docs.upload-post.com/api/bluesky-notifications) | `GET /api/uploadposts/bluesky/notifications` | List notifications (`reasons`, `priority`, `limit`, `cursor`). |
| [`get_bluesky_unread_count`](https://docs.upload-post.com/api/bluesky-notifications) | `GET /api/uploadposts/bluesky/notifications/unread-count` | Unread notification count. |
| [`mark_bluesky_notifications_seen`](https://docs.upload-post.com/api/bluesky-notifications) | `POST /api/uploadposts/bluesky/notifications/seen` | Mark notifications as seen (up to `seen_at`). |
| [`get_bluesky_notification_preferences`](https://docs.upload-post.com/api/bluesky-notifications) | `GET /api/uploadposts/bluesky/notification-preferences` | Notification preferences. |
| [`update_bluesky_notification_preferences`](https://docs.upload-post.com/api/bluesky-notifications) | `POST /api/uploadposts/bluesky/notification-preferences` | Update notification preferences. |
| [`get_bluesky_activity_subscriptions`](https://docs.upload-post.com/api/bluesky-notifications) | `GET /api/uploadposts/bluesky/activity-subscriptions` | Accounts whose activity you are subscribed to. |
| [`set_bluesky_activity_subscription`](https://docs.upload-post.com/api/bluesky-notifications) | `POST /api/uploadposts/bluesky/activity-subscriptions` | Subscribe to (or stop) an account's posts and replies. |

### Bluesky: profile, settings and drafts

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_bluesky_own_profile`](https://docs.upload-post.com/api/bluesky-profile) | `GET /api/uploadposts/bluesky/profile/self` | The connected account's profile record. |
| [`update_bluesky_profile`](https://docs.upload-post.com/api/bluesky-profile) | `POST /api/uploadposts/bluesky/profile/self` | Update the profile (display name, description, `avatar`/`banner` files, links, pinned post...). Fields not sent stay as they are. |
| [`get_bluesky_status`](https://docs.upload-post.com/api/bluesky-profile) | `GET /api/uploadposts/bluesky/status` | Read the live status. |
| [`set_bluesky_status`](https://docs.upload-post.com/api/bluesky-profile) | `POST /api/uploadposts/bluesky/status` | Set the live status. |
| [`clear_bluesky_status`](https://docs.upload-post.com/api/bluesky-profile) | `DELETE /api/uploadposts/bluesky/status` | Clear the live status. |
| [`get_bluesky_settings`](https://docs.upload-post.com/api/bluesky-profile) | `GET /api/uploadposts/bluesky/settings` | Chat and discovery settings. |
| [`update_bluesky_settings`](https://docs.upload-post.com/api/bluesky-profile) | `POST /api/uploadposts/bluesky/settings` | Change chat and discovery settings. |
| [`get_bluesky_preferences`](https://docs.upload-post.com/api/bluesky-profile) | `GET /api/uploadposts/bluesky/preferences` | App preferences (content filters, feeds, muted words...). |
| [`update_bluesky_preferences`](https://docs.upload-post.com/api/bluesky-profile) | `PUT /api/uploadposts/bluesky/preferences` | Replace some app preferences. |
| [`list_bluesky_drafts`](https://docs.upload-post.com/api/bluesky-drafts) | `GET /api/uploadposts/bluesky/drafts` | List drafts. |
| [`create_bluesky_draft`](https://docs.upload-post.com/api/bluesky-drafts) | `POST /api/uploadposts/bluesky/drafts` | Create a draft. |
| [`update_bluesky_draft`](https://docs.upload-post.com/api/bluesky-drafts) | `PATCH /api/uploadposts/bluesky/drafts/{draft_id}` | Replace a draft. |
| [`delete_bluesky_draft`](https://docs.upload-post.com/api/bluesky-drafts) | `DELETE /api/uploadposts/bluesky/drafts/{draft_id}` | Delete a draft. |

### Bluesky: chat

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_bluesky_chat_status`](https://docs.upload-post.com/api/bluesky-chat) | `GET /api/uploadposts/dms/bluesky/status` | Chat status of the account. |
| [`get_bluesky_chat_preferences`](https://docs.upload-post.com/api/bluesky-chat) | `GET /api/uploadposts/dms/bluesky/preferences` | DM notification settings. |
| [`update_bluesky_chat_preferences`](https://docs.upload-post.com/api/bluesky-chat) | `POST /api/uploadposts/dms/bluesky/preferences` | Change DM notification settings. |
| [`export_bluesky_chat`](https://docs.upload-post.com/api/bluesky-chat) | `GET /api/uploadposts/dms/bluesky/export` | Export the account's chat history. |

### Google Business: posts and reviews

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_google_business_posts`](https://docs.upload-post.com/api/google-business-posts) | `GET /api/uploadposts/google-business/posts` | List the location's posts (`location_id`, `page_size`, `page_token`). Edit them with editPost and delete them with unpublishPost. |
| [`get_google_business_post`](https://docs.upload-post.com/api/google-business-posts) | `GET /api/uploadposts/google-business/posts/get` | Read one post (`post_id` or `post_name`). |
| [`list_google_business_reviews`](https://docs.upload-post.com/api/google-business-reviews) | `GET /api/uploadposts/google-business/reviews` | List reviews (`location_id`, `page_size`, `page_token`, `order_by`). |
| [`get_google_business_review`](https://docs.upload-post.com/api/google-business-reviews) | `GET /api/uploadposts/google-business/reviews/get` | Read one review (`review_name`, or `review_id` + `location_id`). |
| [`batch_get_google_business_reviews`](https://docs.upload-post.com/api/google-business-reviews) | `GET /api/uploadposts/google-business/reviews/batch` | Reviews of several locations at once (`location_ids`). |
| [`reply_to_google_business_review`](https://docs.upload-post.com/api/google-business-reviews) | `PUT /api/uploadposts/google-business/reviews/reply` | Reply to a review, or replace the reply (`review_name`, or `review_id` + `location_id`). |
| [`delete_google_business_review_reply`](https://docs.upload-post.com/api/google-business-reviews) | `DELETE /api/uploadposts/google-business/reviews/reply` | Delete the reply to a review. |

### Google Business: gallery and performance

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_google_business_media`](https://docs.upload-post.com/api/google-business-media) | `GET /api/uploadposts/google-business/media` | List the location's gallery. |
| [`get_google_business_media`](https://docs.upload-post.com/api/google-business-media) | `GET /api/uploadposts/google-business/media/get` | Read one gallery item. |
| [`upload_google_business_media`](https://docs.upload-post.com/api/google-business-media) | `POST /api/uploadposts/google-business/media` | Upload a photo or video to the gallery: `file` (local path, stream or Buffer) or `source_url`, plus `category`, `description`, `media_format`. |
| [`update_google_business_media`](https://docs.upload-post.com/api/google-business-media) | `PATCH /api/uploadposts/google-business/media` | Change a gallery item's category. |
| [`delete_google_business_media`](https://docs.upload-post.com/api/google-business-media) | `DELETE /api/uploadposts/google-business/media` | Delete a gallery item. |
| [`list_google_business_customer_media`](https://docs.upload-post.com/api/google-business-media) | `GET /api/uploadposts/google-business/media/customers` | Photos uploaded by customers. |
| [`get_google_business_customer_media`](https://docs.upload-post.com/api/google-business-media) | `GET /api/uploadposts/google-business/media/customers/get` | One customer photo. |
| [`get_google_business_performance`](https://docs.upload-post.com/api/google-business-performance) | `GET /api/uploadposts/google-business/performance` | Daily metrics for any date range (impressions, calls, website clicks, directions...: `metrics`, `start_date`, `end_date`). |
| [`get_google_business_search_keywords`](https://docs.upload-post.com/api/google-business-performance) | `GET /api/uploadposts/google-business/performance/keywords` | Monthly search keywords that showed the location (`start_month`, `end_month`). |

### Google Business: location info

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_google_business_location_info`](https://docs.upload-post.com/api/google-business-info) | `GET /api/uploadposts/google-business/location-info` | Read the location's info (name, address, hours, phones, categories, service area, open status...). |
| [`update_google_business_location_info`](https://docs.upload-post.com/api/google-business-info) | `PATCH /api/uploadposts/google-business/location-info` | Edit the location's info. `edit_mode: "legacy"` (default) or `"strict"` (`dry_run`, `confirm`, `include_edit_status`); `validate_only` in both. |
| [`get_google_business_google_updates`](https://docs.upload-post.com/api/google-business-info) | `GET /api/uploadposts/google-business/location-info/google-updated` | Changes Google suggested for the location (`diff_fields`). |
| [`answer_google_business_google_updates`](https://docs.upload-post.com/api/google-business-info) | `POST /api/uploadposts/google-business/location-info/google-updates` | Accept or reject Google's suggested changes, field by field. |
| [`get_google_business_location_info_extended`](https://docs.upload-post.com/api/google-business-info) | `GET /api/uploadposts/google-business/location-info/extended` | Edit status of each field (experimental). |
| [`list_google_business_locations`](https://docs.upload-post.com/api/google-business-info) | `GET /api/uploadposts/google-business/locations/list` | List locations with filters (`account`, `filter`, `order_by`, `read_mask`, `page_size`, `page_token`). |
| [`get_google_business_pinned_location`](https://docs.upload-post.com/api/google-business-location) | `GET /api/uploadposts/users/google-business-location` | Locations available to a profile and the one pinned for its uploads. |
| [`pin_google_business_location`](https://docs.upload-post.com/api/google-business-location) | `POST /api/uploadposts/users/google-business-location` | Pin the location a profile publishes to (instead of passing gbpLocationId on every upload). |
| [`clear_google_business_location_pin`](https://docs.upload-post.com/api/google-business-location) | `DELETE /api/uploadposts/users/google-business-location` | Clear the pinned location. |

### Google Business: catalogs, attributes, Place Actions, menus, services and lodging

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`search_google_business_categories`](https://docs.upload-post.com/api/google-business-catalogs) | `GET /api/uploadposts/google-business/categories` | Search categories (`region_code`, `language_code`, `query`). |
| [`batch_get_google_business_categories`](https://docs.upload-post.com/api/google-business-catalogs) | `GET /api/uploadposts/google-business/categories/batch` | Category details: service types and more-hours types (`names`). |
| [`search_google_business_chains`](https://docs.upload-post.com/api/google-business-catalogs) | `GET /api/uploadposts/google-business/chains` | Search chains (`name`). |
| [`get_google_business_chain`](https://docs.upload-post.com/api/google-business-catalogs) | `GET /api/uploadposts/google-business/chains/get` | One chain (`chain`). |
| [`search_google_business_google_locations`](https://docs.upload-post.com/api/google-business-catalogs) | `POST /api/uploadposts/google-business/google-locations/search` | Is the business already on Google? Search Google's listings. |
| [`get_google_business_recommended_locations`](https://docs.upload-post.com/api/google-business-catalogs) | `GET /api/uploadposts/google-business/google-locations/recommended` | Locations Google recommends for the account. |
| [`report_google_business_google_location`](https://docs.upload-post.com/api/google-business-catalogs) | `POST /api/uploadposts/google-business/google-locations/report` | Report a wrong listing to Google. |
| [`get_google_business_available_attributes`](https://docs.upload-post.com/api/google-business-attributes) | `GET /api/uploadposts/google-business/attributes/available` | Attributes the location can use. |
| [`get_google_business_attributes`](https://docs.upload-post.com/api/google-business-attributes) | `GET /api/uploadposts/google-business/attributes` | Current attributes of the location. |
| [`update_google_business_attributes`](https://docs.upload-post.com/api/google-business-attributes) | `PATCH /api/uploadposts/google-business/attributes` | Update attributes. |
| [`get_google_business_attributes_google_updated`](https://docs.upload-post.com/api/google-business-attributes) | `GET /api/uploadposts/google-business/attributes/google-updated` | Attributes as Google shows them. |
| [`get_google_business_attributes_extended`](https://docs.upload-post.com/api/google-business-attributes) | `GET /api/uploadposts/google-business/attributes/extended` | Attributes with their edit status (experimental). |
| [`get_google_business_place_action_types`](https://docs.upload-post.com/api/google-business-place-actions) | `GET /api/uploadposts/google-business/place-actions/types` | Place Action types (booking, ordering, shopping links...) the location can use. |
| [`list_google_business_place_actions`](https://docs.upload-post.com/api/google-business-place-actions) | `GET /api/uploadposts/google-business/place-actions` | List Place Action links. |
| [`get_google_business_place_action`](https://docs.upload-post.com/api/google-business-place-actions) | `GET /api/uploadposts/google-business/place-actions/get` | Read one Place Action link (`link`). |
| [`create_google_business_place_action`](https://docs.upload-post.com/api/google-business-place-actions) | `POST /api/uploadposts/google-business/place-actions` | Create a Place Action link. |
| [`update_google_business_place_action`](https://docs.upload-post.com/api/google-business-place-actions) | `PATCH /api/uploadposts/google-business/place-actions` | Edit or switch off a Place Action link. |
| [`delete_google_business_place_action`](https://docs.upload-post.com/api/google-business-place-actions) | `DELETE /api/uploadposts/google-business/place-actions` | Delete a Place Action link. |
| [`get_google_business_food_menus`](https://docs.upload-post.com/api/google-business-menus-services) | `GET /api/uploadposts/google-business/food-menus` | Food menus of the location. |
| [`update_google_business_food_menus`](https://docs.upload-post.com/api/google-business-menus-services) | `PUT /api/uploadposts/google-business/food-menus` | Replace the food menus. |
| [`get_google_business_services`](https://docs.upload-post.com/api/google-business-menus-services) | `GET /api/uploadposts/google-business/services` | Services of the location. |
| [`update_google_business_services`](https://docs.upload-post.com/api/google-business-menus-services) | `PUT /api/uploadposts/google-business/services` | Replace the services. |
| [`get_google_business_lodging`](https://docs.upload-post.com/api/google-business-lodging) | `GET /api/uploadposts/google-business/lodging` | Lodging data of a hotel (`read_mask`). |
| [`update_google_business_lodging`](https://docs.upload-post.com/api/google-business-lodging) | `PATCH /api/uploadposts/google-business/lodging` | Update lodging data. |
| [`get_google_business_lodging_google_updated`](https://docs.upload-post.com/api/google-business-lodging) | `GET /api/uploadposts/google-business/lodging/google-updated` | Lodging data as Google shows it. |

### Google Business: accounts and verification (reads)

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_google_business_accounts`](https://docs.upload-post.com/api/google-business-accounts) | `GET /api/uploadposts/google-business/accounts` | Google Business accounts and location groups (`type`). |
| [`get_google_business_account`](https://docs.upload-post.com/api/google-business-accounts) | `GET /api/uploadposts/google-business/accounts/get` | Read one account (`account`). |
| [`create_google_business_account`](https://docs.upload-post.com/api/google-business-accounts) | `POST /api/uploadposts/google-business/accounts` | Create a location group or user group (`type`, `account_name`, `confirm`). |
| [`list_google_business_admins`](https://docs.upload-post.com/api/google-business-accounts) | `GET /api/uploadposts/google-business/admins` | Admins of an account or a location (`scope`, `location_id`). |
| [`list_google_business_invitations`](https://docs.upload-post.com/api/google-business-accounts) | `GET /api/uploadposts/google-business/invitations` | Pending invitations of an account. |
| [`get_google_business_verification_state`](https://docs.upload-post.com/api/google-business-verification) | `GET /api/uploadposts/google-business/verification/state` | Whether the location is verified and in good standing. |
| [`get_google_business_verification_options`](https://docs.upload-post.com/api/google-business-verification) | `POST /api/uploadposts/google-business/verification/options` | Verification methods available for the location. |
| [`list_google_business_verifications`](https://docs.upload-post.com/api/google-business-verification) | `GET /api/uploadposts/google-business/verifications` | Past verifications of the location. |

## AutoDM monitors (one post)

A monitor answers every new comment on one post: a private DM on Instagram, a
public reply on TikTok, YouTube, Facebook, Threads and Bluesky. Monitors stop
after 15 days and a profile can create 2 per day (account-wide Instagram and Facebook rules
are below, in AutoDM rules).

```python
monitor = client.start_autodm("my-profile", "Thanks! Check your DMs",
                              post_url="https://www.instagram.com/p/XXXX/", trigger_keywords=["info"])
client.get_autodm_status(include_inactive=True)
client.get_autodm_logs(monitor["monitor_id"])
client.pause_autodm(monitor["monitor_id"])   # also resume_autodm, stop_autodm, delete_autodm
```

## YouTube management

Video details and your daily allowance, thumbnails, playlists, captions, the
comments inbox, search and catalogs, subscriptions, ratings and reports, channel
settings, live broadcasts and streams, and the live chat. Same rules as above
(required arguments positional, every other keyword sent, files go multipart).
Destructive or hard-to-undo calls need `confirm=True`, which the SDK never adds
for you (`400 confirmation_required` otherwise). These calls share a daily
allowance per account, in YouTube quota units: check it with `get_youtube_quota()`.

```python
videos = client.get_youtube_videos("my-profile", ids="dQw4w9WgXcQ")
client.upload_youtube_caption("my-profile", "dQw4w9WgXcQ", language="es", file="es.srt")
srt = client.download_youtube_caption("my-profile", "AUieDa...", tfmt="srt")   # text
client.moderate_youtube_comments("my-profile", ["Ugz..."], "rejected", confirm=True)
live = client.create_youtube_broadcast("my-profile", title="Live Q&A", scheduled_start_time="2026-12-01T18:00:00Z")
client.transition_youtube_broadcast("my-profile", live["broadcast"]["id"], "live", confirm=True)
```

Editing a published video goes through `edit_post(user, "youtube", video_id, ...)`
with YouTube's own names (`privacyStatus`, `categoryId`, `publishAt`,
`hasPaidProductPlacement`...), plus `localizations`, `localizations_remove` and
`brand_partner`.

### YouTube: videos, thumbnail and quota

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_youtube_videos`](https://docs.upload-post.com/api/youtube-videos) | `GET /api/uploadposts/youtube/videos` | Full details of videos: status, processing, statistics, translations, paid placement... (`ids`, `chart` or `my_rating`; `parts`, `include_owner_details`). |
| [`get_youtube_quota`](https://docs.upload-post.com/api/youtube-videos) | `GET /api/uploadposts/youtube/quota` | Your account's daily allowance for the YouTube management endpoints and what is left. |
| [`set_youtube_thumbnail`](https://docs.upload-post.com/api/youtube-thumbnail) | `POST /api/uploadposts/youtube/thumbnail` | Set a video's thumbnail: `thumbnail` (local file, stream or Buffer) or `thumbnail_url`. |

### YouTube: playlists

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_youtube_playlists`](https://docs.upload-post.com/api/youtube-playlists) | `GET /api/uploadposts/youtube/playlists` | List the channel's playlists (or `ids`). |
| [`create_youtube_playlist`](https://docs.upload-post.com/api/youtube-playlists) | `POST /api/uploadposts/youtube/playlists` | Create a playlist (`title`, `description`, `privacy_status`, `default_language`, `localizations`...). |
| [`update_youtube_playlist`](https://docs.upload-post.com/api/youtube-playlists) | `PATCH /api/uploadposts/youtube/playlists/{playlist_id}` | Edit a playlist (only what you send changes). |
| [`delete_youtube_playlist`](https://docs.upload-post.com/api/youtube-playlists) | `DELETE /api/uploadposts/youtube/playlists/{playlist_id}` | Delete a playlist (needs `confirm: true`; the videos stay). |
| [`list_youtube_playlist_items`](https://docs.upload-post.com/api/youtube-playlists) | `GET /api/uploadposts/youtube/playlists/{playlist_id}/items` | Videos of a playlist. |
| [`add_youtube_playlist_item`](https://docs.upload-post.com/api/youtube-playlists) | `POST /api/uploadposts/youtube/playlists/{playlist_id}/items` | Add a video to a playlist (`video_id`, `position`, `note`). |
| [`update_youtube_playlist_item`](https://docs.upload-post.com/api/youtube-playlists) | `PATCH /api/uploadposts/youtube/playlists/{playlist_id}/items/{item_id}` | Reorder a playlist video or change its note. |
| [`delete_youtube_playlist_item`](https://docs.upload-post.com/api/youtube-playlists) | `DELETE /api/uploadposts/youtube/playlists/{playlist_id}/items/{item_id}` | Remove a video from a playlist (needs `confirm: true`). |
| [`get_youtube_playlist_image`](https://docs.upload-post.com/api/youtube-playlists) | `GET /api/uploadposts/youtube/playlists/{playlist_id}/image` | The playlist's custom image. |
| [`set_youtube_playlist_image`](https://docs.upload-post.com/api/youtube-playlists) | `POST /api/uploadposts/youtube/playlists/{playlist_id}/image` | Add the playlist image: `image` (local file, stream or Buffer) or `image_url`. |
| [`replace_youtube_playlist_image`](https://docs.upload-post.com/api/youtube-playlists) | `PUT /api/uploadposts/youtube/playlists/{playlist_id}/image` | Replace the playlist image (same fields, needs `confirm: true`). |
| [`delete_youtube_playlist_image`](https://docs.upload-post.com/api/youtube-playlists) | `DELETE /api/uploadposts/youtube/playlists/{playlist_id}/image` | Remove the playlist image (needs `confirm: true`). |

### YouTube: captions

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_youtube_captions`](https://docs.upload-post.com/api/youtube-captions) | `GET /api/uploadposts/youtube/captions` | Caption tracks of a video. |
| [`upload_youtube_caption`](https://docs.upload-post.com/api/youtube-captions) | `POST /api/uploadposts/youtube/captions` | Add a caption track: `file` (local file, stream or Buffer) or `file_url`, plus `language`, `name`, `is_draft`. |
| [`update_youtube_caption`](https://docs.upload-post.com/api/youtube-captions) | `PUT /api/uploadposts/youtube/captions/{caption_id}` | Replace a track's file and/or publish a draft (`is_draft: false`). |
| [`download_youtube_caption`](https://docs.upload-post.com/api/youtube-captions) | `GET /api/uploadposts/youtube/captions/{caption_id}/download` | Download a track (`tfmt`: srt, vtt, sbv, scc, ttml; `tlang` to translate). Returns the file's text. |
| [`delete_youtube_caption`](https://docs.upload-post.com/api/youtube-captions) | `DELETE /api/uploadposts/youtube/captions/{caption_id}` | Delete a track (needs `confirm: true`). |

### YouTube: comments inbox

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_youtube_comments`](https://docs.upload-post.com/api/youtube-comments) | `GET /api/uploadposts/youtube/comments` | Comment threads of a video (`video_id`), of the whole channel (`scope: "channel"`) or by `ids`; `moderation_status`, `order`, `search_terms`... |
| [`list_youtube_comment_replies`](https://docs.upload-post.com/api/youtube-comments) | `GET /api/uploadposts/youtube/comments/replies` | Replies to a comment (`parent_id`) or comments by `ids`. |
| [`create_youtube_comment`](https://docs.upload-post.com/api/youtube-comments) | `POST /api/uploadposts/youtube/comments` | Reply to a comment (`parent_id`) or comment on a video (`video_id`); `idempotency_key` optional. |
| [`update_youtube_comment`](https://docs.upload-post.com/api/youtube-comments) | `PATCH /api/uploadposts/youtube/comments/{comment_id}` | Edit your own comment (`text`). |
| [`delete_youtube_comment`](https://docs.upload-post.com/api/youtube-comments) | `DELETE /api/uploadposts/youtube/comments/{comment_id}` | Delete your own comment (needs `confirm: true`). |
| [`moderate_youtube_comments`](https://docs.upload-post.com/api/youtube-comments) | `POST /api/uploadposts/youtube/comments/moderate` | Approve, hold or reject comments of your channel (`rejected` needs `confirm: true`; `ban_author`). |

### YouTube: search and catalogs

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`search_youtube`](https://docs.upload-post.com/api/youtube-search-catalogs) | `GET /api/uploadposts/youtube/search` | Search videos, channels and playlists (`q`, `for_mine`, `channel_id`, `type`, `order`...). |
| [`get_youtube_categories`](https://docs.upload-post.com/api/youtube-search-catalogs) | `GET /api/uploadposts/youtube/categories` | Video categories of a region (`region`, `hl`, `assignable_only`). |
| [`get_youtube_languages`](https://docs.upload-post.com/api/youtube-search-catalogs) | `GET /api/uploadposts/youtube/languages` | Languages YouTube supports (`hl`). |
| [`get_youtube_regions`](https://docs.upload-post.com/api/youtube-search-catalogs) | `GET /api/uploadposts/youtube/regions` | Regions (countries) YouTube supports (`hl`). |
| [`get_youtube_abuse_reasons`](https://docs.upload-post.com/api/youtube-search-catalogs) | `GET /api/uploadposts/youtube/abuse-reasons` | Reasons for an abuse report (`hl`). |

### YouTube: subscriptions, ratings, reports and activity

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_youtube_subscriptions`](https://docs.upload-post.com/api/youtube-channel-actions) | `GET /api/uploadposts/youtube/subscriptions` | Channels the connected channel subscribes to (or its subscribers). |
| [`subscribe_youtube_channel`](https://docs.upload-post.com/api/youtube-channel-actions) | `POST /api/uploadposts/youtube/subscriptions` | Subscribe the connected channel to a channel (`channel_id`). |
| [`unsubscribe_youtube_channel`](https://docs.upload-post.com/api/youtube-channel-actions) | `DELETE /api/uploadposts/youtube/subscriptions/{subscription_id}` | Unsubscribe. |
| [`rate_youtube_video`](https://docs.upload-post.com/api/youtube-channel-actions) | `POST /api/uploadposts/youtube/videos/{video_id}/rate` | Like, dislike or remove the rating of a video (`rating`: like, dislike, none). |
| [`get_youtube_rating`](https://docs.upload-post.com/api/youtube-channel-actions) | `GET /api/uploadposts/youtube/videos/rating` | The channel's rating of up to 50 videos. |
| [`report_youtube_video_abuse`](https://docs.upload-post.com/api/youtube-channel-actions) | `POST /api/uploadposts/youtube/videos/{video_id}/report-abuse` | Report a video (needs `confirm: true`; it cannot be withdrawn). |
| [`get_youtube_activities`](https://docs.upload-post.com/api/youtube-channel-actions) | `GET /api/uploadposts/youtube/activities` | Activity of the channel (uploads, likes, playlist additions...). |

### YouTube: channel settings

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_youtube_channel`](https://docs.upload-post.com/api/youtube-channel) | `GET /api/uploadposts/youtube/channel` | Read the connected channel (settings, branding, translations, statistics). |
| [`update_youtube_channel`](https://docs.upload-post.com/api/youtube-channel) | `PATCH /api/uploadposts/youtube/channel` | Change the channel settings or translations (only what you send changes). |
| [`lookup_youtube_channel`](https://docs.upload-post.com/api/youtube-channel) | `GET /api/uploadposts/youtube/channel/lookup` | Public data of any channel (`for_handle`, `channel_id`...). |
| [`set_youtube_channel_banner`](https://docs.upload-post.com/api/youtube-channel) | `POST /api/uploadposts/youtube/channel/banner` | Upload and apply the banner: `image` (local file, stream or Buffer) or `image_url`. |
| [`list_youtube_channel_sections`](https://docs.upload-post.com/api/youtube-channel) | `GET /api/uploadposts/youtube/channel/sections` | Sections of the channel page. |
| [`create_youtube_channel_section`](https://docs.upload-post.com/api/youtube-channel) | `POST /api/uploadposts/youtube/channel/sections` | Create a section. |
| [`update_youtube_channel_section`](https://docs.upload-post.com/api/youtube-channel) | `PATCH /api/uploadposts/youtube/channel/sections/{section_id}` | Edit or move a section. |
| [`delete_youtube_channel_section`](https://docs.upload-post.com/api/youtube-channel) | `DELETE /api/uploadposts/youtube/channel/sections/{section_id}` | Delete a section (needs `confirm: true`). |
| [`set_youtube_watermark`](https://docs.upload-post.com/api/youtube-channel) | `POST /api/uploadposts/youtube/channel/watermark` | Set the watermark: `image` (local file, stream or Buffer) or `image_url`, `timing_type`, `offset_ms`, `duration_ms` (needs `confirm: true`). |
| [`remove_youtube_watermark`](https://docs.upload-post.com/api/youtube-channel) | `DELETE /api/uploadposts/youtube/channel/watermark` | Remove the watermark (needs `confirm: true`). |

### YouTube: live broadcasts and streams

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`list_youtube_broadcasts`](https://docs.upload-post.com/api/youtube-live) | `GET /api/uploadposts/youtube/live/broadcasts` | List live broadcasts (`status`, `ids`...). |
| [`create_youtube_broadcast`](https://docs.upload-post.com/api/youtube-live) | `POST /api/uploadposts/youtube/live/broadcasts` | Create a broadcast (`title`, `scheduled_start_time`, `privacy_status`...). |
| [`get_youtube_broadcast`](https://docs.upload-post.com/api/youtube-live) | `GET /api/uploadposts/youtube/live/broadcasts/{broadcast_id}` | One broadcast. |
| [`update_youtube_broadcast`](https://docs.upload-post.com/api/youtube-live) | `PATCH /api/uploadposts/youtube/live/broadcasts/{broadcast_id}` | Edit a broadcast. |
| [`delete_youtube_broadcast`](https://docs.upload-post.com/api/youtube-live) | `DELETE /api/uploadposts/youtube/live/broadcasts/{broadcast_id}` | Delete a broadcast (needs `confirm: true`). |
| [`bind_youtube_broadcast`](https://docs.upload-post.com/api/youtube-live) | `POST /api/uploadposts/youtube/live/broadcasts/{broadcast_id}/bind` | Bind a stream to the broadcast (`stream_id`), or unbind it. |
| [`transition_youtube_broadcast`](https://docs.upload-post.com/api/youtube-live) | `POST /api/uploadposts/youtube/live/broadcasts/{broadcast_id}/transition` | Go `testing`, `live` or `complete` (`live` and `complete` need `confirm: true`). |
| [`insert_youtube_cuepoint`](https://docs.upload-post.com/api/youtube-live) | `POST /api/uploadposts/youtube/live/broadcasts/{broadcast_id}/cuepoint` | Insert an ad break. |
| [`list_youtube_streams`](https://docs.upload-post.com/api/youtube-live) | `GET /api/uploadposts/youtube/live/streams` | List streams. |
| [`create_youtube_stream`](https://docs.upload-post.com/api/youtube-live) | `POST /api/uploadposts/youtube/live/streams` | Create a stream (its key is a secret). |
| [`get_youtube_stream`](https://docs.upload-post.com/api/youtube-live) | `GET /api/uploadposts/youtube/live/streams/{stream_id}` | One stream. |
| [`update_youtube_stream`](https://docs.upload-post.com/api/youtube-live) | `PATCH /api/uploadposts/youtube/live/streams/{stream_id}` | Edit a stream. |
| [`delete_youtube_stream`](https://docs.upload-post.com/api/youtube-live) | `DELETE /api/uploadposts/youtube/live/streams/{stream_id}` | Delete a stream (needs `confirm: true`; encoders using its key stop). |

### YouTube: live chat, polls and moderation

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| [`get_youtube_live_chat`](https://docs.upload-post.com/api/youtube-live-chat) | `GET /api/uploadposts/youtube/live/chat` | Read the live chat (`broadcast_id` or `live_chat_id`, `page_token`). |
| [`send_youtube_live_chat_message`](https://docs.upload-post.com/api/youtube-live-chat) | `POST /api/uploadposts/youtube/live/chat` | Post a message or a poll in the live chat (`idempotency_key` optional). |
| [`close_youtube_live_chat_poll`](https://docs.upload-post.com/api/youtube-live-chat) | `POST /api/uploadposts/youtube/live/chat/polls/{message_id}/close` | Close a poll. |
| [`delete_youtube_live_chat_message`](https://docs.upload-post.com/api/youtube-live-chat) | `DELETE /api/uploadposts/youtube/live/chat/messages/{message_id}` | Delete a chat message (needs `confirm: true`). |
| [`list_youtube_live_moderators`](https://docs.upload-post.com/api/youtube-live-chat) | `GET /api/uploadposts/youtube/live/moderators` | Moderators of the live chat. |
| [`add_youtube_live_moderator`](https://docs.upload-post.com/api/youtube-live-chat) | `POST /api/uploadposts/youtube/live/moderators` | Add a moderator (`channel_id`). |
| [`remove_youtube_live_moderator`](https://docs.upload-post.com/api/youtube-live-chat) | `DELETE /api/uploadposts/youtube/live/moderators/{moderator_id}` | Remove a moderator (the `id` from the list; needs `confirm: true`). |
| [`ban_youtube_live_chat_user`](https://docs.upload-post.com/api/youtube-live-chat) | `POST /api/uploadposts/youtube/live/bans` | Ban a user from the chat (`permanent` or `temporary` with `ban_duration_seconds`; needs `confirm: true`). |
| [`unban_youtube_live_chat_user`](https://docs.upload-post.com/api/youtube-live-chat) | `DELETE /api/uploadposts/youtube/live/bans/{ban_id}` | Lift a ban. |
| [`list_youtube_super_chats`](https://docs.upload-post.com/api/youtube-live-chat) | `GET /api/uploadposts/youtube/live/super-chats` | Super Chats and Super Stickers received. |

## Not generally available yet

<!-- openapi:availability -->
These hand-written methods call operations that are **not generally available yet**: they answer an error (usually HTTP 503) until the feature is switched on for your account. Generated from `codegen/openapi.json`.

| Method | Endpoint | Until it is switched on |
| :-- | :-- | :-- |
| `list_youtube_broadcasts` | `GET /api/uploadposts/youtube/live/broadcasts` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `create_youtube_broadcast` | `POST /api/uploadposts/youtube/live/broadcasts` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_broadcast` | `GET /api/uploadposts/youtube/live/broadcasts/{broadcast_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_broadcast` | `PATCH /api/uploadposts/youtube/live/broadcasts/{broadcast_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_broadcast` | `DELETE /api/uploadposts/youtube/live/broadcasts/{broadcast_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `bind_youtube_broadcast` | `POST /api/uploadposts/youtube/live/broadcasts/{broadcast_id}/bind` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `transition_youtube_broadcast` | `POST /api/uploadposts/youtube/live/broadcasts/{broadcast_id}/transition` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `insert_youtube_cuepoint` | `POST /api/uploadposts/youtube/live/broadcasts/{broadcast_id}/cuepoint` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_streams` | `GET /api/uploadposts/youtube/live/streams` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `create_youtube_stream` | `POST /api/uploadposts/youtube/live/streams` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_stream` | `GET /api/uploadposts/youtube/live/streams/{stream_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_stream` | `PATCH /api/uploadposts/youtube/live/streams/{stream_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_stream` | `DELETE /api/uploadposts/youtube/live/streams/{stream_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_live_chat` | `GET /api/uploadposts/youtube/live/chat` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `send_youtube_live_chat_message` | `POST /api/uploadposts/youtube/live/chat` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `close_youtube_live_chat_poll` | `POST /api/uploadposts/youtube/live/chat/polls/{message_id}/close` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_live_chat_message` | `DELETE /api/uploadposts/youtube/live/chat/messages/{message_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_live_moderators` | `GET /api/uploadposts/youtube/live/moderators` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `add_youtube_live_moderator` | `POST /api/uploadposts/youtube/live/moderators` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `remove_youtube_live_moderator` | `DELETE /api/uploadposts/youtube/live/moderators/{moderator_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `ban_youtube_live_chat_user` | `POST /api/uploadposts/youtube/live/bans` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `unban_youtube_live_chat_user` | `DELETE /api/uploadposts/youtube/live/bans/{ban_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_super_chats` | `GET /api/uploadposts/youtube/live/super-chats` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_comments` | `GET /api/uploadposts/youtube/comments` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `create_youtube_comment` | `POST /api/uploadposts/youtube/comments` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_comment_replies` | `GET /api/uploadposts/youtube/comments/replies` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `moderate_youtube_comments` | `POST /api/uploadposts/youtube/comments/moderate` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_comment` | `PATCH /api/uploadposts/youtube/comments/{comment_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_comment` | `DELETE /api/uploadposts/youtube/comments/{comment_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_categories` | `GET /api/uploadposts/youtube/categories` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_languages` | `GET /api/uploadposts/youtube/languages` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_regions` | `GET /api/uploadposts/youtube/regions` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_abuse_reasons` | `GET /api/uploadposts/youtube/abuse-reasons` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `search_youtube` | `GET /api/uploadposts/youtube/search` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_subscriptions` | `GET /api/uploadposts/youtube/subscriptions` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `subscribe_youtube_channel` | `POST /api/uploadposts/youtube/subscriptions` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `unsubscribe_youtube_channel` | `DELETE /api/uploadposts/youtube/subscriptions/{subscription_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_rating` | `GET /api/uploadposts/youtube/videos/rating` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `rate_youtube_video` | `POST /api/uploadposts/youtube/videos/{video_id}/rate` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `report_youtube_video_abuse` | `POST /api/uploadposts/youtube/videos/{video_id}/report-abuse` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_activities` | `GET /api/uploadposts/youtube/activities` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_channel` | `GET /api/uploadposts/youtube/channel` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_channel` | `PATCH /api/uploadposts/youtube/channel` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `lookup_youtube_channel` | `GET /api/uploadposts/youtube/channel/lookup` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `set_youtube_channel_banner` | `POST /api/uploadposts/youtube/channel/banner` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_channel_sections` | `GET /api/uploadposts/youtube/channel/sections` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `create_youtube_channel_section` | `POST /api/uploadposts/youtube/channel/sections` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_channel_section` | `PATCH /api/uploadposts/youtube/channel/sections/{section_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_channel_section` | `DELETE /api/uploadposts/youtube/channel/sections/{section_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `set_youtube_watermark` | `POST /api/uploadposts/youtube/channel/watermark` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `remove_youtube_watermark` | `DELETE /api/uploadposts/youtube/channel/watermark` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_playlists` | `GET /api/uploadposts/youtube/playlists` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `create_youtube_playlist` | `POST /api/uploadposts/youtube/playlists` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_playlist` | `PATCH /api/uploadposts/youtube/playlists/{playlist_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_playlist` | `DELETE /api/uploadposts/youtube/playlists/{playlist_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_playlist_items` | `GET /api/uploadposts/youtube/playlists/{playlist_id}/items` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `add_youtube_playlist_item` | `POST /api/uploadposts/youtube/playlists/{playlist_id}/items` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_playlist_item` | `PATCH /api/uploadposts/youtube/playlists/{playlist_id}/items/{item_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_playlist_item` | `DELETE /api/uploadposts/youtube/playlists/{playlist_id}/items/{item_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `get_youtube_playlist_image` | `GET /api/uploadposts/youtube/playlists/{playlist_id}/image` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `set_youtube_playlist_image` | `POST /api/uploadposts/youtube/playlists/{playlist_id}/image` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `replace_youtube_playlist_image` | `PUT /api/uploadposts/youtube/playlists/{playlist_id}/image` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_playlist_image` | `DELETE /api/uploadposts/youtube/playlists/{playlist_id}/image` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `list_youtube_captions` | `GET /api/uploadposts/youtube/captions` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `upload_youtube_caption` | `POST /api/uploadposts/youtube/captions` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `update_youtube_caption` | `PUT /api/uploadposts/youtube/captions/{caption_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `delete_youtube_caption` | `DELETE /api/uploadposts/youtube/captions/{caption_id}` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
| `download_youtube_caption` | `GET /api/uploadposts/youtube/captions/{caption_id}/download` | Off by default: answers `503` with `youtube_feature_disabled` until the feature is available. |
<!-- /openapi:availability -->

## Everything else in the API

Every operation of the [API reference](https://docs.upload-post.com) has a method. The ones below are generated from the OpenAPI spec, so they stay in step with it.

<!-- openapi:methods -->
Generated from the OpenAPI spec (`codegen/openapi.json`) by `codegen/generate.py`. Required fields are positional arguments; every other API field goes in `**params` by its API name.
Methods marked *not generally available* answer HTTP 503 until the feature is switched on for your account.

### Telegram

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `send_telegram_gift` | `POST /api/uploadposts/telegram/gifts` | Send a gift from the bot's Stars. *Not generally available.* |
| `gift_telegram_premium` | `POST /api/uploadposts/telegram/gifts/premium` | Gift Telegram Premium from the bot's Stars. *Not generally available.* |
| `get_telegram_payment_settings` | `GET /api/uploadposts/telegram/payments/settings` | Automatic pre-checkout rules. |
| `update_telegram_payment_settings` | `PUT /api/uploadposts/telegram/payments/settings` | Set automatic pre-checkout rules. |
| `set_telegram_updates` | `POST /api/uploadposts/telegram/updates` | Turn Telegram updates on or off. *Not generally available.* |
| `answer_telegram_query` | `POST /api/uploadposts/telegram/answer` | Answer a Telegram query. |
| `get_telegram_business_connections` | `GET /api/uploadposts/telegram/business-connections` | Telegram Business connections. *Not generally available.* |
| `get_telegram_business_profile` | `GET /api/uploadposts/telegram/business-profile` | Telegram Business account. *Not generally available.* |
| `update_telegram_business_profile` | `PATCH /api/uploadposts/telegram/business-profile` | Update the Telegram Business profile. *Not generally available.* |
| `post_telegram_story` | `POST /api/uploadposts/telegram/business-stories` | Post a Telegram story. *Not generally available.* |
| `edit_telegram_story` | `PATCH /api/uploadposts/telegram/business-stories` | Edit a Telegram story. *Not generally available.* |
| `delete_telegram_story` | `DELETE /api/uploadposts/telegram/business-stories` | Delete a Telegram story. *Not generally available.* |
| `repost_telegram_story` | `POST /api/uploadposts/telegram/business-stories/repost` | Repost a Telegram story. *Not generally available.* |
| `get_telegram_business_gifts` | `GET /api/uploadposts/telegram/business-gifts` | Telegram Business gifts. *Not generally available.* |
| `manage_telegram_business_gift` | `POST /api/uploadposts/telegram/business-gifts` | Convert, upgrade, transfer or delete a gift. *Not generally available.* |
| `get_telegram_business_stars` | `GET /api/uploadposts/telegram/business-stars` | Telegram Business Stars balance. *Not generally available.* |
| `transfer_telegram_business_stars` | `POST /api/uploadposts/telegram/business-stars/transfer` | Move Stars to the bot. *Not generally available.* |

### Content Upload

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `analyze_shorts` | `POST /api/uploadposts/analyze-shorts` | AI titles and captions for a short video. |
| `rewrite_captions` | `POST /api/uploadposts/rewrite-captions` | Translate or rewrite captions with AI. |
| `create_media_upload` | `POST /api/uploadposts/media-uploads` | Get a signed URL to upload a file. |
| `complete_media_upload` | `POST /api/uploadposts/media-uploads/{upload_id}/complete` | Confirm a signed upload. |
| `get_media_upload` | `GET /api/uploadposts/media-uploads/{upload_id}` | Get a signed upload. |
| `delete_media_upload` | `DELETE /api/uploadposts/media-uploads/{upload_id}` | Delete a signed upload. |

### Upload Management

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `get_scheduled_post` | `GET /api/uploadposts/schedule/{job_id}` | Get a scheduled post. |
| `get_scheduled_post_thumbnail` | `GET /api/uploadposts/schedule/{job_id}/thumbnail` | Get a scheduled post's thumbnail. |
| `get_scheduled_post_preview` | `GET /api/uploadposts/schedule/{job_id}/preview` | Preview URLs of a scheduled post. |

### Platform Integration

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `create_pinterest_board` | `POST /api/uploadposts/pinterest/boards` | Create a Pinterest board. |
| `query_youtube_analytics` | `GET /api/uploadposts/youtube/analytics/query` | Run a YouTube Analytics channel report. *Not generally available.* |
| `list_youtube_analytics_reports` | `GET /api/uploadposts/youtube/analytics/reports` | YouTube Analytics report catalog. *Not generally available.* |
| `list_youtube_analytics_groups` | `GET /api/uploadposts/youtube/analytics/groups` | List YouTube Analytics groups. *Not generally available.* |
| `list_youtube_analytics_group_items` | `GET /api/uploadposts/youtube/analytics/groups/{group_id}/items` | List the items of a YouTube Analytics group. *Not generally available.* |
| `get_youtube_analytics_usage` | `GET /api/uploadposts/youtube/analytics/usage` | Daily allowance of YouTube Analytics and bulk reports. *Not generally available.* |
| `list_youtube_report_types` | `GET /api/uploadposts/youtube/reporting/report-types` | List YouTube bulk report types. *Not generally available.* |
| `list_youtube_reporting_jobs` | `GET /api/uploadposts/youtube/reporting/jobs` | List YouTube reporting jobs. *Not generally available.* |
| `create_youtube_reporting_job` | `POST /api/uploadposts/youtube/reporting/jobs` | Create a YouTube reporting job. *Not generally available.* |
| `get_youtube_reporting_job` | `GET /api/uploadposts/youtube/reporting/jobs/{job_id}` | Get a YouTube reporting job. *Not generally available.* |
| `delete_youtube_reporting_job` | `DELETE /api/uploadposts/youtube/reporting/jobs/{job_id}` | Delete a YouTube reporting job. *Not generally available.* |
| `list_youtube_reports` | `GET /api/uploadposts/youtube/reporting/jobs/{job_id}/reports` | List the reports of a YouTube reporting job. *Not generally available.* |
| `get_youtube_report` | `GET /api/uploadposts/youtube/reporting/jobs/{job_id}/reports/{report_id}` | Get a YouTube report. *Not generally available.* |
| `download_youtube_report` | `GET /api/uploadposts/youtube/reporting/jobs/{job_id}/reports/{report_id}/download` | Download a YouTube report (CSV). *Not generally available.* |
| `get_youtube_push` | `GET /api/uploadposts/youtube/push` | YouTube new video notifications status. *Not generally available.* |
| `enable_youtube_push` | `POST /api/uploadposts/youtube/push` | Turn on YouTube new video notifications. *Not generally available.* |
| `disable_youtube_push` | `DELETE /api/uploadposts/youtube/push` | Turn off YouTube new video notifications. *Not generally available.* |
| `get_instagram_publishing_limit` | `GET /api/uploadposts/instagram/publishing_limit` | Instagram publishing quota. |
| `get_threads_publishing_limit` | `GET /api/uploadposts/threads/publishing_limit` | Threads publishing quota. |
| `list_pinterest_board_sections` | `GET /api/uploadposts/pinterest/boards/{board_id}/sections` | List the sections of a Pinterest board. |
| `create_pinterest_board_section` | `POST /api/uploadposts/pinterest/boards/{board_id}/sections` | Create a section in a Pinterest board. |
| `get_facebook_page_info` | `GET /api/uploadposts/facebook/page-info` | Read a Facebook Page's public info. |
| `update_facebook_page_info` | `PATCH /api/uploadposts/facebook/page-info` | Update a Facebook Page's public info. |
| `get_facebook_insights` | `GET /api/uploadposts/facebook/insights` | Read Facebook Page, post or video Insights on demand. |
| `list_facebook_video_captions` | `GET /api/uploadposts/facebook/videos/{video_id}/captions` | List the captions of a Facebook Page video. |
| `update_facebook_video_captions` | `POST /api/uploadposts/facebook/videos/{video_id}/captions` | Upload, set default or delete captions of a Facebook Page video. |
| `list_facebook_page_ratings` | `GET /api/uploadposts/facebook/ratings` | List a Facebook Page's reviews and recommendations. |
| `list_facebook_page_tagged_posts` | `GET /api/uploadposts/facebook/tagged` | List posts that tag a Facebook Page. |
| `list_reddit_subreddits` | `GET /api/uploadposts/reddit/subreddits` | Subreddits the Reddit account belongs to. |
| `get_reddit_post_types` | `GET /api/uploadposts/reddit/post-types` | Post types a subreddit allows. |
| `list_reddit_flairs` | `GET /api/uploadposts/reddit/flairs` | Post flairs of a subreddit. |
| `get_reddit_detailed_posts` | `GET /api/uploadposts/reddit/detailed-posts/` | Get Reddit detailed posts. |
| `search_threads_locations` | `GET /api/uploadposts/threads/locations` | Search Threads locations to tag. |
| `get_threads_location` | `GET /api/uploadposts/threads/locations/{location_id}` | Get a Threads location. |
| `list_threads_mentions` | `GET /api/uploadposts/threads/mentions` | List posts that mention the Threads account. |
| `search_threads_posts` | `GET /api/uploadposts/threads/search` | Search public Threads posts by keyword or topic tag. |
| `list_threads_recent_searches` | `GET /api/uploadposts/threads/search/recent` | Recently searched Threads keywords. |
| `lookup_threads_profile` | `GET /api/uploadposts/threads/profiles/{username}` | Look up a public Threads profile. |
| `list_threads_profile_posts` | `GET /api/uploadposts/threads/profiles/{username}/posts` | List a public Threads profile's posts. |
| `list_threads_ghost_posts` | `GET /api/uploadposts/threads/ghost-posts` | List the account's Threads ghost posts. |
| `get_threads_geo_gating_eligibility` | `GET /api/uploadposts/threads/geo-gating` | Whether the Threads account can geo-gate posts. |
| `list_threads_pending_replies` | `GET /api/uploadposts/threads/pending-replies` | List pending replies of a Threads post. |
| `list_instagram_stories` | `GET /api/uploadposts/instagram/stories` | Instagram stories live now. |
| `list_instagram_tagged_media` | `GET /api/uploadposts/instagram/tagged` | Instagram posts where the account is tagged. |

### User Management

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `get_user_profile` | `GET /api/uploadposts/users/{username}` | Get a specific user profile. |
| `rename_user_profile` | `PATCH /api/uploadposts/users/{username}` | Rename a user profile. |
| `disconnect_social_account` | `DELETE /api/uploadposts/users/social` | Disconnect a social account from a profile. |
| `connect_discord_credentials` | `POST /api/uploadposts/users/discord/credentials` | Connect Discord with credentials. |
| `connect_telegram_credentials` | `POST /api/uploadposts/users/telegram/credentials` | Connect Telegram with credentials. |
| `connect_slack_credentials` | `POST /api/uploadposts/users/slack/credentials` | Connect Slack with credentials. |
| `connect_mastodon_credentials` | `POST /api/uploadposts/users/mastodon/credentials` | Connect Mastodon with credentials. |
| `connect_nostr_credentials` | `POST /api/uploadposts/users/nostr/credentials` | Connect Nostr with credentials. |
| `connect_lemmy_credentials` | `POST /api/uploadposts/users/lemmy/credentials` | Connect Lemmy with credentials. |
| `connect_devto_credentials` | `POST /api/uploadposts/users/devto/credentials` | Connect Dev.to with credentials. |
| `connect_hashnode_credentials` | `POST /api/uploadposts/users/hashnode/credentials` | Connect Hashnode with credentials. |
| `connect_wordpress_credentials` | `POST /api/uploadposts/users/wordpress/credentials` | Connect WordPress with credentials. |
| `connect_whop_credentials` | `POST /api/uploadposts/users/whop/credentials` | Connect Whop with credentials. |
| `connect_listmonk_credentials` | `POST /api/uploadposts/users/listmonk/credentials` | Connect Listmonk with credentials. |
| `list_facebook_page_choices` | `GET /api/uploadposts/users/facebook-page` | List the Facebook Pages a profile can publish to. |
| `set_facebook_page` | `POST /api/uploadposts/users/facebook-page` | Select the Facebook Page used when publishing. |
| `clear_facebook_page` | `DELETE /api/uploadposts/users/facebook-page` | Clear the selected Facebook Page. |
| `list_linkedin_page_choices` | `GET /api/uploadposts/users/linkedin-page` | List the LinkedIn Pages a profile can publish to. |
| `set_linkedin_page` | `POST /api/uploadposts/users/linkedin-page` | Select the LinkedIn Page used when publishing. |
| `clear_linkedin_page` | `DELETE /api/uploadposts/users/linkedin-page` | Clear the selected LinkedIn Page. |
| `connect_bluesky_credentials` | `POST /api/uploadposts/users/bluesky/credentials` | Connect Bluesky with an app password. |

### Authentication

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `get_current_user` | `GET /api/uploadposts/me` | Get current user. |
| `start_oauth_connection` | `POST /api/uploadposts/oauth/{platform}/start` | Connect API: start connecting a social account. |

### FFmpeg Editor

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `create_ffmpeg_job` | `POST /api/uploadposts/ffmpeg/jobs/upload` | Create FFmpeg job. |
| `get_ffmpeg_job_status` | `GET /api/uploadposts/ffmpeg/jobs/{job_id}` | Get FFmpeg job status. |
| `download_ffmpeg_result` | `GET /api/uploadposts/ffmpeg/jobs/{job_id}/download` | Download FFmpeg result. |
| `get_ffmpeg_consumption` | `GET /api/uploadposts/ffmpeg/consumption` | Get FFmpeg consumption. |

### Webhooks

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `list_webhook_subscriptions` | `GET /api/uploadposts/webhooks/subscriptions` | List webhook subscriptions. *Not generally available.* |
| `create_webhook_subscription` | `POST /api/uploadposts/webhooks/subscriptions` | Create a webhook subscription. *Not generally available.* |
| `get_webhook_subscription` | `GET /api/uploadposts/webhooks/subscriptions/{subscription_id}` | Get a webhook subscription. *Not generally available.* |
| `delete_webhook_subscription` | `DELETE /api/uploadposts/webhooks/subscriptions/{subscription_id}` | Delete a webhook subscription. *Not generally available.* |
| `test_webhook_subscription` | `POST /api/uploadposts/webhooks/subscriptions/{subscription_id}/test` | Send a test event to a subscription. *Not generally available.* |
| `test_notifications` | `POST /api/uploadposts/users/notifications/test` | Send a test notification. |

### Instagram Interactions

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `delete_comment_post` | `POST /api/uploadposts/comments/delete` | Delete a comment (POST alias). |
| `delete_bluesky_chat_account` | `POST /api/uploadposts/dms/bluesky/account/delete` | Delete the Bluesky chat account. *Not generally available.* |
| `list_bluesky_mutual_groups` | `GET /api/uploadposts/dms/bluesky/groups` | Bluesky groups shared with someone. *Not generally available.* |
| `create_bluesky_group` | `POST /api/uploadposts/dms/bluesky/groups` | Create a Bluesky group chat. *Not generally available.* |
| `edit_bluesky_group` | `PATCH /api/uploadposts/dms/bluesky/groups/{conversation_id}` | Rename, lock or unlock a Bluesky group. *Not generally available.* |
| `list_bluesky_group_members` | `GET /api/uploadposts/dms/bluesky/groups/{conversation_id}/members` | Bluesky group members. *Not generally available.* |
| `add_bluesky_group_members` | `POST /api/uploadposts/dms/bluesky/groups/{conversation_id}/members` | Add members to a Bluesky group. *Not generally available.* |
| `remove_bluesky_group_members` | `DELETE /api/uploadposts/dms/bluesky/groups/{conversation_id}/members` | Remove members from a Bluesky group. *Not generally available.* |
| `manage_bluesky_join_link` | `POST /api/uploadposts/dms/bluesky/groups/{conversation_id}/join-link` | Manage a Bluesky group join link. *Not generally available.* |
| `list_bluesky_join_requests` | `GET /api/uploadposts/dms/bluesky/groups/{conversation_id}/join-requests` | Pending requests to join a Bluesky group. *Not generally available.* |
| `answer_bluesky_join_request` | `POST /api/uploadposts/dms/bluesky/groups/{conversation_id}/join-requests` | Answer or withdraw a Bluesky join request. *Not generally available.* |
| `preview_bluesky_join_links` | `GET /api/uploadposts/dms/bluesky/join-links` | Preview Bluesky join links. *Not generally available.* |
| `join_bluesky_group` | `POST /api/uploadposts/dms/bluesky/join-links` | Ask to join a Bluesky group. *Not generally available.* |
| `download_dm_media` | `GET /api/uploadposts/dms/media` | Download a DM attachment. |
| `edit_whatsapp_template` | `PATCH /api/uploadposts/dms/templates` | Edit a WhatsApp template. |
| `list_whatsapp_blocked_users` | `GET /api/uploadposts/dms/whatsapp/blocked` | List blocked WhatsApp users. |
| `block_whatsapp_users` | `POST /api/uploadposts/dms/whatsapp/blocked` | Block WhatsApp users. |
| `unblock_whatsapp_users` | `DELETE /api/uploadposts/dms/whatsapp/blocked` | Unblock WhatsApp users. |
| `get_whatsapp_automation` | `GET /api/uploadposts/dms/whatsapp/automation` | WhatsApp commands and ice breakers. |
| `set_whatsapp_automation` | `POST /api/uploadposts/dms/whatsapp/automation` | Set WhatsApp commands and ice breakers. |
| `get_whatsapp_number` | `GET /api/uploadposts/dms/whatsapp/number` | WhatsApp number status. |
| `update_whatsapp_number` | `POST /api/uploadposts/dms/whatsapp/number` | Change WhatsApp display name or PIN. |
| `get_whatsapp_analytics` | `GET /api/uploadposts/dms/whatsapp/analytics` | WhatsApp analytics. |
| `enable_whatsapp_template_insights` | `POST /api/uploadposts/dms/whatsapp/analytics` | Enable WhatsApp template analytics. |
| `list_whatsapp_template_library` | `GET /api/uploadposts/dms/whatsapp/templates/library` | WhatsApp template library. |
| `get_instagram_messaging_profile` | `GET /api/uploadposts/dms/instagram/profile` | Read the Instagram ice breakers and persistent menu. |
| `set_instagram_messaging_profile` | `POST /api/uploadposts/dms/instagram/profile` | Set the Instagram ice breakers and/or persistent menu. |
| `delete_instagram_messaging_profile` | `DELETE /api/uploadposts/dms/instagram/profile` | Remove the Instagram ice breakers and/or persistent menu. |

### Bluesky

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `bluesky_graph_action` | `POST /api/uploadposts/bluesky/graph` | Follow, block or mute (one target per call). *Not generally available.* |
| `list_bluesky_lists` | `GET /api/uploadposts/bluesky/lists` | The account's lists. *Not generally available.* |
| `create_bluesky_list` | `POST /api/uploadposts/bluesky/lists` | Create a list. *Not generally available.* |
| `get_bluesky_list` | `GET /api/uploadposts/bluesky/lists/{list_id}` | A list and its members. *Not generally available.* |
| `update_bluesky_list` | `PATCH /api/uploadposts/bluesky/lists/{list_id}` | Update a list. *Not generally available.* |
| `delete_bluesky_list` | `DELETE /api/uploadposts/bluesky/lists/{list_id}` | Delete a list and its members. *Not generally available.* |
| `list_bluesky_list_members` | `GET /api/uploadposts/bluesky/lists/{list_id}/members` | List members. *Not generally available.* |
| `add_bluesky_list_member` | `POST /api/uploadposts/bluesky/lists/{list_id}/members` | Add a member. *Not generally available.* |
| `remove_bluesky_list_member` | `DELETE /api/uploadposts/bluesky/lists/{list_id}/members` | Remove a member. *Not generally available.* |
| `opt_out_bluesky_list` | `POST /api/uploadposts/bluesky/lists/opt-out` | Ask not to appear in a reference list. *Not generally available.* |
| `remove_opt_out_bluesky_list` | `DELETE /api/uploadposts/bluesky/lists/opt-out` | Withdraw the opt-out. *Not generally available.* |
| `list_bluesky_starter_packs` | `GET /api/uploadposts/bluesky/starter-packs` | The account's starter packs. *Not generally available.* |
| `create_bluesky_starter_pack` | `POST /api/uploadposts/bluesky/starter-packs` | Create a starter pack. *Not generally available.* |
| `get_bluesky_starter_pack` | `GET /api/uploadposts/bluesky/starter-packs/{pack_id}` | A starter pack. *Not generally available.* |
| `update_bluesky_starter_pack` | `PATCH /api/uploadposts/bluesky/starter-packs/{pack_id}` | Update a starter pack. *Not generally available.* |
| `delete_bluesky_starter_pack` | `DELETE /api/uploadposts/bluesky/starter-packs/{pack_id}` | Delete a starter pack. *Not generally available.* |
| `list_bluesky_feeds` | `GET /api/uploadposts/bluesky/feeds` | Feeds declared by the account. *Not generally available.* |
| `create_bluesky_feed` | `POST /api/uploadposts/bluesky/feeds` | Declare a custom feed. *Not generally available.* |
| `update_bluesky_feed` | `PATCH /api/uploadposts/bluesky/feeds/{rkey}` | Update a feed declaration. *Not generally available.* |
| `delete_bluesky_feed` | `DELETE /api/uploadposts/bluesky/feeds/{rkey}` | Delete a feed declaration. *Not generally available.* |
| `report_on_bluesky` | `POST /api/uploadposts/bluesky/report` | Report a post or account to Bluesky moderation. *Not generally available.* |

### Teams and Approvals

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `list_post_approvals` | `GET /api/uploadposts/approvals` | List posts awaiting approval. *Not generally available.* |
| `get_post_approval` | `GET /api/uploadposts/approvals/{approval_id}` | Get a post awaiting approval. *Not generally available.* |
| `edit_post_approval` | `PATCH /api/uploadposts/approvals/{approval_id}` | Edit a post awaiting approval. *Not generally available.* |
| `withdraw_post_approval` | `DELETE /api/uploadposts/approvals/{approval_id}` | Withdraw or discard a post awaiting approval. *Not generally available.* |
| `approve_post_approval` | `POST /api/uploadposts/approvals/{approval_id}/approve` | Approve a post. *Not generally available.* |
| `reject_post_approval` | `POST /api/uploadposts/approvals/{approval_id}/reject` | Reject a post. *Not generally available.* |
| `list_client_post_approvals` | `GET /api/uploadposts/approvals/client` | End client: list posts to approve. *Not generally available.* |
| `approve_client_post_approval` | `POST /api/uploadposts/approvals/client/{approval_id}/approve` | End client: approve a post. *Not generally available.* |
| `reject_client_post_approval` | `POST /api/uploadposts/approvals/client/{approval_id}/reject` | End client: reject a post. *Not generally available.* |
| `get_team_roles` | `GET /api/uploadposts/teams/roles` | Team roles and your role. |
| `list_team_audit` | `GET /api/uploadposts/teams/audit` | Team activity log. |

### Feedback

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `send_feedback` | `POST /api/uploadposts/feedback` | Send feedback to the Upload-Post team. |

### Google Business

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `update_google_business_account` | `PATCH /api/uploadposts/google-business/accounts` | Rename a Google Business account. *Not generally available.* |
| `create_google_business_admin` | `POST /api/uploadposts/google-business/admins` | Invite an admin. *Not generally available.* |
| `update_google_business_admin` | `PATCH /api/uploadposts/google-business/admins` | Change an admin's role. *Not generally available.* |
| `delete_google_business_admin` | `DELETE /api/uploadposts/google-business/admins` | Remove an admin. *Not generally available.* |
| `accept_google_business_invitation` | `POST /api/uploadposts/google-business/invitations/accept` | Accept an invitation. *Not generally available.* |
| `decline_google_business_invitation` | `POST /api/uploadposts/google-business/invitations/decline` | Decline an invitation. *Not generally available.* |
| `transfer_google_business_location` | `POST /api/uploadposts/google-business/locations/transfer` | Transfer a location to another account. *Not generally available.* |
| `create_google_business_location` | `POST /api/uploadposts/google-business/locations/create` | Create a location. *Not generally available.* |
| `delete_google_business_location` | `DELETE /api/uploadposts/google-business/locations/delete` | Delete a location. *Not generally available.* |
| `get_google_business_notification_settings` | `GET /api/uploadposts/google-business/notifications` | Get real-time notification settings. *Not generally available.* |
| `update_google_business_notification_settings` | `PUT /api/uploadposts/google-business/notifications` | Turn real-time notifications on or off. *Not generally available.* |
| `start_google_business_verification` | `POST /api/uploadposts/google-business/verification/start` | Start a verification. *Not generally available.* |
| `complete_google_business_verification` | `POST /api/uploadposts/google-business/verification/complete` | Enter the verification code. *Not generally available.* |
| `generate_google_business_verification_token` | `POST /api/uploadposts/google-business/verification/token` | Get an instant verification token. *Not generally available.* |

### ChatGPT Ads

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `connect_chatgpt_ads_account` | `POST /api/uploadposts/ads/chatgpt/connect` | Connect a ChatGPT Ads account. |
| `list_chatgpt_ads_accounts` | `GET /api/uploadposts/ads/chatgpt/accounts` | List connected ChatGPT Ads accounts. |
| `disconnect_chatgpt_ads_account` | `DELETE /api/uploadposts/ads/chatgpt/accounts/{ad_account_id}` | Disconnect a ChatGPT Ads account. |
| `get_chatgpt_ads_account` | `GET /api/uploadposts/ads/chatgpt/account` | Get live ad account metadata. |
| `list_chatgpt_ads_campaigns` | `GET /api/uploadposts/ads/chatgpt/campaigns` | List campaigns. |
| `create_chatgpt_ads_campaign` | `POST /api/uploadposts/ads/chatgpt/campaigns` | Create a campaign. |
| `get_chatgpt_ads_campaign` | `GET /api/uploadposts/ads/chatgpt/campaigns/{campaign_id}` | Get a campaign. |
| `update_chatgpt_ads_campaign` | `POST /api/uploadposts/ads/chatgpt/campaigns/{campaign_id}` | Update a campaign. |
| `activate_chatgpt_ads_campaign` | `POST /api/uploadposts/ads/chatgpt/campaigns/{campaign_id}/activate` | Activate a campaign. |
| `pause_chatgpt_ads_campaign` | `POST /api/uploadposts/ads/chatgpt/campaigns/{campaign_id}/pause` | Pause a campaign. |
| `archive_chatgpt_ads_campaign` | `POST /api/uploadposts/ads/chatgpt/campaigns/{campaign_id}/archive` | Archive a campaign. |
| `get_chatgpt_ads_campaign_insights` | `GET /api/uploadposts/ads/chatgpt/campaigns/{campaign_id}/insights` | Get campaign insights. |
| `list_chatgpt_ads_ad_groups` | `GET /api/uploadposts/ads/chatgpt/adgroups` | List ad groups. |
| `create_chatgpt_ads_ad_group` | `POST /api/uploadposts/ads/chatgpt/adgroups` | Create an ad group. |
| `get_chatgpt_ads_ad_group` | `GET /api/uploadposts/ads/chatgpt/adgroups/{ad_group_id}` | Get an ad group. |
| `update_chatgpt_ads_ad_group` | `POST /api/uploadposts/ads/chatgpt/adgroups/{ad_group_id}` | Update an ad group. |
| `activate_chatgpt_ads_ad_group` | `POST /api/uploadposts/ads/chatgpt/adgroups/{ad_group_id}/activate` | Activate an ad group. |
| `pause_chatgpt_ads_ad_group` | `POST /api/uploadposts/ads/chatgpt/adgroups/{ad_group_id}/pause` | Pause an ad group. |
| `archive_chatgpt_ads_ad_group` | `POST /api/uploadposts/ads/chatgpt/adgroups/{ad_group_id}/archive` | Archive an ad group. |
| `get_chatgpt_ads_ad_group_insights` | `GET /api/uploadposts/ads/chatgpt/adgroups/{ad_group_id}/insights` | Get ad group insights. |
| `list_chatgpt_ads_ads` | `GET /api/uploadposts/ads/chatgpt/ads` | List ads. |
| `create_chatgpt_ads_ad` | `POST /api/uploadposts/ads/chatgpt/ads` | Create an ad. |
| `get_chatgpt_ads_ad` | `GET /api/uploadposts/ads/chatgpt/ads/{ad_id}` | Get an ad. |
| `update_chatgpt_ads_ad` | `POST /api/uploadposts/ads/chatgpt/ads/{ad_id}` | Update an ad. |
| `activate_chatgpt_ads_ad` | `POST /api/uploadposts/ads/chatgpt/ads/{ad_id}/activate` | Activate an ad. |
| `pause_chatgpt_ads_ad` | `POST /api/uploadposts/ads/chatgpt/ads/{ad_id}/pause` | Pause an ad. |
| `archive_chatgpt_ads_ad` | `POST /api/uploadposts/ads/chatgpt/ads/{ad_id}/archive` | Archive an ad. |
| `get_chatgpt_ads_ad_insights` | `GET /api/uploadposts/ads/chatgpt/ads/{ad_id}/insights` | Get ad insights. |
| `preview_chatgpt_ads_ad` | `POST /api/uploadposts/ads/chatgpt/ads/{ad_id}/preview` | Preview an ad. |
| `upload_chatgpt_ads_creative` | `POST /api/uploadposts/ads/chatgpt/creatives` | Upload a creative image. |
| `get_chatgpt_ads_account_insights` | `GET /api/uploadposts/ads/chatgpt/insights` | Get ad account insights. |
| `promote_chatgpt_ads` | `POST /api/uploadposts/ads/chatgpt/promote` | Launch an ad in one call. |

### X

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `get_xmentions` | `GET /api/uploadposts/x/mentions` | Mentions of the whole X account. |
| `read_x` | `GET /api/uploadposts/x/read/{kind}` | Read X data (search, counts, likers, reposters, quotes, bookmarks, followers, lists, trends, analytics). |
| `manage_xlists` | `POST /api/uploadposts/x/lists` | Create, edit, delete X lists and add or remove members. |

### Pinterest

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `read_pinterest_api` | `GET /api/uploadposts/pinterest/api/{endpoint}` | Read Pinterest API v5 (boards, board sections, Pins). |
| `post_pinterest_api` | `POST /api/uploadposts/pinterest/api/{endpoint}` | Pinterest API v5 POST (create a board or a board section). |
| `patch_pinterest_api` | `PATCH /api/uploadposts/pinterest/api/{endpoint}` | Pinterest API v5 PATCH (update a board or a board section). |
| `delete_pinterest_api` | `DELETE /api/uploadposts/pinterest/api/{endpoint}` | Pinterest API v5 DELETE (delete a board or a board section). |

### TikTok Ads

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `start_tiktok_ads_connection` | `POST /api/uploadposts/ads/tiktok/connect` | Start connecting a TikTok ad account. |
| `list_tiktok_ads_grant_advertisers` | `GET /api/uploadposts/ads/tiktok/grants/{grant_id}/advertisers` | List the ad accounts an authorization reaches. |
| `list_tiktok_ads_accounts` | `GET /api/uploadposts/ads/tiktok/accounts` | List connected TikTok ad accounts. |
| `connect_tiktok_ads_account` | `POST /api/uploadposts/ads/tiktok/accounts` | Connect an ad account of an authorization. |
| `disconnect_tiktok_ads_account` | `DELETE /api/uploadposts/ads/tiktok/accounts/{advertiser_id}` | Disconnect a TikTok ad account. |
| `get_tiktok_ads_account` | `GET /api/uploadposts/ads/tiktok/account` | Get the TikTok ad account. |
| `update_tiktok_ads_account` | `PATCH /api/uploadposts/ads/tiktok/account` | Update the TikTok ad account or ad account budgets. |
| `boost_tiktok_post` | `POST /api/uploadposts/ads/tiktok/boost` | Promote an existing TikTok post (Spark Ads). |
| `list_tiktok_spark_posts` | `GET /api/uploadposts/ads/tiktok/spark/posts` | List posts available for Spark Ads. |
| `pause_tiktok_campaign` | `POST /api/uploadposts/ads/tiktok/campaigns/{campaign_id}/pause` | Pause a TikTok campaign. |
| `resume_tiktok_campaign` | `POST /api/uploadposts/ads/tiktok/campaigns/{campaign_id}/resume` | Resume a TikTok campaign. |
| `delete_tiktok_campaign` | `POST /api/uploadposts/ads/tiktok/campaigns/{campaign_id}/delete` | Delete a TikTok campaign. |
| `pause_tiktok_adgroup` | `POST /api/uploadposts/ads/tiktok/adgroups/{adgroup_id}/pause` | Pause a TikTok ad group. |
| `resume_tiktok_adgroup` | `POST /api/uploadposts/ads/tiktok/adgroups/{adgroup_id}/resume` | Resume a TikTok ad group. |
| `delete_tiktok_adgroup` | `POST /api/uploadposts/ads/tiktok/adgroups/{adgroup_id}/delete` | Delete a TikTok ad group. |
| `pause_tiktok_ad` | `POST /api/uploadposts/ads/tiktok/ads/{ad_id}/pause` | Pause a TikTok ad. |
| `resume_tiktok_ad` | `POST /api/uploadposts/ads/tiktok/ads/{ad_id}/resume` | Resume a TikTok ad. |
| `delete_tiktok_ad` | `POST /api/uploadposts/ads/tiktok/ads/{ad_id}/delete` | Delete a TikTok ad. |
| `list_tiktok_ads_locations` | `GET /api/uploadposts/ads/tiktok/locations` | List countries for a goal. |
| `list_tiktok_ads_interests` | `GET /api/uploadposts/ads/tiktok/interests` | List interest categories. |
| `list_tiktok_campaigns` | `GET /api/uploadposts/ads/tiktok/campaigns` | List TikTok campaigns. |
| `create_tiktok_campaign` | `POST /api/uploadposts/ads/tiktok/campaigns` | Create a TikTok campaign. |
| `list_tiktok_adgroups` | `GET /api/uploadposts/ads/tiktok/adgroups` | List TikTok ad groups. |
| `create_tiktok_adgroup` | `POST /api/uploadposts/ads/tiktok/adgroups` | Create a TikTok ad group. |
| `list_tiktok_ads` | `GET /api/uploadposts/ads/tiktok/ads` | List TikTok ads. |
| `create_tiktok_ad` | `POST /api/uploadposts/ads/tiktok/ads` | Create a TikTok ad. |
| `get_tiktok_ads_insights` | `GET /api/uploadposts/ads/tiktok/insights` | Report TikTok ads metrics. |
| `get_tiktok_campaign_insights` | `GET /api/uploadposts/ads/tiktok/campaigns/{campaign_id}/insights` | Report one TikTok campaign. |
| `get_tiktok_adgroup_insights` | `GET /api/uploadposts/ads/tiktok/adgroups/{adgroup_id}/insights` | Report one TikTok ad group. |
| `get_tiktok_ad_insights` | `GET /api/uploadposts/ads/tiktok/ads/{ad_id}/insights` | Report one TikTok ad. |
| `list_tiktok_ads_videos` | `GET /api/uploadposts/ads/tiktok/creatives/videos` | List or search library videos. |
| `upload_tiktok_video_creative` | `POST /api/uploadposts/ads/tiktok/creatives/videos` | Upload a video to the ad account. |
| `list_tiktok_ads_images` | `GET /api/uploadposts/ads/tiktok/creatives/images` | List or search library images. |
| `upload_tiktok_image_creative` | `POST /api/uploadposts/ads/tiktok/creatives/images` | Upload an image to the ad account. |
| `list_tiktok_ads_identities` | `GET /api/uploadposts/ads/tiktok/identities` | List TikTok identities of the ad account. |
| `create_tiktok_ads_identity` | `POST /api/uploadposts/ads/tiktok/identities` | Create a TikTok custom identity. |
| `list_tiktok_ads_pixels` | `GET /api/uploadposts/ads/tiktok/pixels` | List the pixels of the ad account. |
| `create_tiktok_ads_pixel` | `POST /api/uploadposts/ads/tiktok/pixels` | Create a pixel in the ad account. |
| `list_tiktok_ads_audiences` | `GET /api/uploadposts/ads/tiktok/audiences` | List custom and lookalike audiences. |
| `create_tiktok_customer_file_audience` | `POST /api/uploadposts/ads/tiktok/audiences/customer-file` | Create a custom audience from emails or phones. |
| `create_tiktok_lookalike_audience` | `POST /api/uploadposts/ads/tiktok/audiences/lookalike` | Create a lookalike audience. |
| `update_tiktok_campaign` | `PATCH /api/uploadposts/ads/tiktok/campaigns/{campaign_id}` | Edit a TikTok campaign. |
| `update_tiktok_ad_group` | `PATCH /api/uploadposts/ads/tiktok/adgroups/{adgroup_id}` | Edit a TikTok ad group. |
| `update_tiktok_ad` | `PATCH /api/uploadposts/ads/tiktok/ads/{ad_id}` | Edit a TikTok ad. |
| `delete_tiktok_audience` | `POST /api/uploadposts/ads/tiktok/audiences/{audience_id}/delete` | Delete a TikTok custom audience. |
| `estimate_tiktok_ads_audience_size` | `POST /api/uploadposts/ads/tiktok/adgroups/audience-estimate` | Estimate the audience size of a TikTok targeting. |
| `update_tiktok_ads_adgroup_budgets` | `POST /api/uploadposts/ads/tiktok/adgroups/budgets` | Update the budgets of several TikTok ad groups. |
| `get_tiktok_ads_adgroup_quota` | `GET /api/uploadposts/ads/tiktok/adgroups/quota` | TikTok ad group quota. |
| `list_tiktok_ads_apps` | `GET /api/uploadposts/ads/tiktok/apps` | List apps. |
| `create_tiktok_ads_app` | `POST /api/uploadposts/ads/tiktok/apps` | Create an app. |
| `get_tiktok_ads_app` | `GET /api/uploadposts/ads/tiktok/apps/{app_id}` | Get an app. |
| `update_tiktok_ads_app` | `PATCH /api/uploadposts/ads/tiktok/apps/{app_id}` | Update an app. |
| `list_tiktok_ads_app_optimization_events` | `GET /api/uploadposts/ads/tiktok/apps/{app_id}/optimization-events` | Optimization events of an app. |
| `get_tiktok_ads_attribution_sources` | `GET /api/uploadposts/ads/tiktok/attribution/sources` | Attribution sources of an app. |
| `get_tiktok_ads_attribution_windows` | `GET /api/uploadposts/ads/tiktok/attribution/windows` | Attribution windows. |
| `list_tiktok_ads_campaign_labels` | `GET /api/uploadposts/ads/tiktok/campaign-labels` | List TikTok campaign labels. |
| `get_tiktok_ads_campaign_copy_task` | `GET /api/uploadposts/ads/tiktok/campaigns/copy-tasks/{task_id}` | Status of a TikTok campaign copy task. |
| `get_tiktok_ads_campaign_quota` | `GET /api/uploadposts/ads/tiktok/campaigns/quota` | TikTok campaign, ad group, ad and split-test quotas. |
| `copy_tiktok_ads_campaign` | `POST /api/uploadposts/ads/tiktok/campaigns/{campaign_id}/copy` | Copy a TikTok campaign. |
| `create_tiktok_ads_change_log_task` | `POST /api/uploadposts/ads/tiktok/change-log/tasks` | Create a TikTok Ads change log task. |
| `get_tiktok_ads_change_log_task` | `GET /api/uploadposts/ads/tiktok/change-log/tasks/{task_id}` | Status of a TikTok Ads change log task. |
| `download_tiktok_ads_change_log_task` | `GET /api/uploadposts/ads/tiktok/change-log/tasks/{task_id}/download` | Download a TikTok Ads change log. |
| `list_tiktok_ads_crm_event_sets` | `GET /api/uploadposts/ads/tiktok/crm-event-sets` | List CRM event sets. |
| `create_tiktok_ads_crm_event_set` | `POST /api/uploadposts/ads/tiktok/crm-event-sets` | Create a CRM event set. |
| `list_tiktok_ads_custom_conversions` | `GET /api/uploadposts/ads/tiktok/custom-conversions` | List custom conversions. |
| `create_tiktok_ads_custom_conversion` | `POST /api/uploadposts/ads/tiktok/custom-conversions` | Create a custom conversion. |
| `get_tiktok_ads_custom_conversion` | `GET /api/uploadposts/ads/tiktok/custom-conversions/{custom_conversion_id}` | Get a custom conversion. |
| `update_tiktok_ads_custom_conversion` | `PATCH /api/uploadposts/ads/tiktok/custom-conversions/{custom_conversion_id}` | Update a custom conversion. |
| `delete_tiktok_ads_custom_conversion` | `POST /api/uploadposts/ads/tiktok/custom-conversions/{custom_conversion_id}/delete` | Delete a custom conversion. |
| `get_tiktok_ads_diagnoses` | `GET /api/uploadposts/ads/tiktok/diagnoses` | TikTok Ads diagnoses of ad groups. |
| `get_tiktok_ads_search_health` | `GET /api/uploadposts/ads/tiktok/diagnoses/search-health` | TikTok Ads Search Ads campaign health. |
| `report_tiktok_ads_events` | `POST /api/uploadposts/ads/tiktok/events` | Report events (Events API 2.0). |
| `get_tiktok_ads_music_authorization` | `GET /api/uploadposts/ads/tiktok/identities/music-authorization` | Music authorization of a TikTok post. |
| `get_tiktok_ads_identity` | `GET /api/uploadposts/ads/tiktok/identities/{identity_id}` | Get a TikTok identity. |
| `delete_tiktok_ads_identity` | `POST /api/uploadposts/ads/tiktok/identities/{identity_id}/delete` | Delete a TikTok custom identity. |
| `list_tiktok_ads_identity_lives` | `GET /api/uploadposts/ads/tiktok/identities/{identity_id}/lives` | LIVE videos of a TikTok identity. |
| `list_tiktok_ads_message_event_sets` | `GET /api/uploadposts/ads/tiktok/message-event-sets` | List message event sets (click to message). |
| `list_tiktok_ads_mmm_requests` | `GET /api/uploadposts/ads/tiktok/mmm/requests` | History of TikTok MMM data requests. |
| `create_tiktok_ads_mmm_request` | `POST /api/uploadposts/ads/tiktok/mmm/requests` | Request TikTok Media Mix Modeling data. |
| `get_tiktok_ads_mmm_request` | `GET /api/uploadposts/ads/tiktok/mmm/requests/{mmm_request_id}` | Status of a TikTok MMM data request. |
| `download_tiktok_ads_mmm_request` | `GET /api/uploadposts/ads/tiktok/mmm/requests/{mmm_request_id}/download` | Download TikTok MMM data. |
| `list_tiktok_ads_negative_keywords` | `GET /api/uploadposts/ads/tiktok/negative-keywords` | List TikTok Search Ads negative keywords. |
| `add_tiktok_ads_negative_keywords` | `POST /api/uploadposts/ads/tiktok/negative-keywords` | Add TikTok Search Ads negative keywords. |
| `update_tiktok_ads_negative_keyword` | `PATCH /api/uploadposts/ads/tiktok/negative-keywords` | Update a TikTok Search Ads negative keyword. |
| `delete_tiktok_ads_negative_keywords` | `POST /api/uploadposts/ads/tiktok/negative-keywords/delete` | Delete TikTok Search Ads negative keywords. |
| `download_tiktok_ads_negative_keywords` | `GET /api/uploadposts/ads/tiktok/negative-keywords/download` | Download TikTok Search Ads negative keywords. |
| `list_tiktok_ads_offline_event_sets` | `GET /api/uploadposts/ads/tiktok/offline-event-sets` | List offline event sets. |
| `create_tiktok_ads_offline_event_set` | `POST /api/uploadposts/ads/tiktok/offline-event-sets` | Create an offline event set. |
| `update_tiktok_ads_offline_event_set` | `PATCH /api/uploadposts/ads/tiktok/offline-event-sets/{event_set_id}` | Update an offline event set. |
| `delete_tiktok_ads_offline_event_set` | `POST /api/uploadposts/ads/tiktok/offline-event-sets/{event_set_id}/delete` | Delete an offline event set. |
| `list_tiktok_ads_instant_page_events` | `GET /api/uploadposts/ads/tiktok/pixels/instant-page-events` | Instant Page events. |
| `update_tiktok_ads_pixel` | `PATCH /api/uploadposts/ads/tiktok/pixels/{pixel_id}` | Update a pixel. |
| `create_tiktok_ads_pixel_events` | `POST /api/uploadposts/ads/tiktok/pixels/{pixel_id}/events` | Create pixel events. |
| `update_tiktok_ads_pixel_event` | `PATCH /api/uploadposts/ads/tiktok/pixels/{pixel_id}/events` | Update a pixel event. |
| `delete_tiktok_ads_pixel_event` | `POST /api/uploadposts/ads/tiktok/pixels/{pixel_id}/events/delete` | Delete a pixel event. |
| `get_tiktok_ads_pixel_stats` | `GET /api/uploadposts/ads/tiktok/pixels/{pixel_id}/stats` | Pixel event statistics. |
| `create_tiktok_ads_reach_frequency_adgroup` | `POST /api/uploadposts/ads/tiktok/reach-frequency/adgroups` | Create a TikTok Reach & Frequency ad group. |
| `get_tiktok_ads_reach_frequency_estimates` | `GET /api/uploadposts/ads/tiktok/reach-frequency/adgroups/estimates` | Estimates of TikTok Reach & Frequency ad groups. |
| `update_tiktok_ads_reach_frequency_adgroup` | `PATCH /api/uploadposts/ads/tiktok/reach-frequency/adgroups/{adgroup_id}` | Update a TikTok Reach & Frequency ad group. |
| `get_tiktok_ads_reach_frequency_contract` | `GET /api/uploadposts/ads/tiktok/reach-frequency/contracts` | TikTok Reach & Frequency contract. |
| `estimate_tiktok_ads_reach_frequency` | `GET /api/uploadposts/ads/tiktok/reach-frequency/estimate` | Estimate TikTok Reach & Frequency inventory. |
| `cancel_tiktok_ads_reach_frequency_orders` | `POST /api/uploadposts/ads/tiktok/reach-frequency/orders/cancel` | Cancel TikTok Reach & Frequency orders. |
| `get_tiktok_ads_reach_frequency_timezones` | `GET /api/uploadposts/ads/tiktok/reach-frequency/timezones` | TikTok Reach & Frequency delivery time zones. |
| `get_tiktok_ads_ad_benchmarks` | `GET /api/uploadposts/ads/tiktok/reports/ad-benchmarks` | TikTok Ads benchmarks of your ads. |
| `get_tiktok_ads_bid_protection` | `GET /api/uploadposts/ads/tiktok/reports/bid-protection` | TikTok Ads bid protection statuses. |
| `get_tiktok_ads_bid_protection_history` | `GET /api/uploadposts/ads/tiktok/reports/bid-protection/history` | TikTok Ads bid protection history. |
| `get_tiktok_ads_creative_report` | `GET /api/uploadposts/ads/tiktok/reports/creative` | TikTok Ads creative report. |
| `get_tiktok_ads_creative_fatigue` | `GET /api/uploadposts/ads/tiktok/reports/creative-fatigue` | TikTok Ads creative fatigue detection. |
| `get_tiktok_ads_gmv_max_report` | `GET /api/uploadposts/ads/tiktok/reports/gmv-max` | TikTok Ads GMV Max campaign report. |
| `get_tiktok_ads_smart_plus_report` | `GET /api/uploadposts/ads/tiktok/reports/smart-plus` | TikTok Ads Upgraded Smart+ creative overview report. |
| `get_tiktok_ads_smart_plus_breakdown` | `GET /api/uploadposts/ads/tiktok/reports/smart-plus/breakdown` | TikTok Ads Upgraded Smart+ creative breakdown report. |
| `create_tiktok_ads_report_task` | `POST /api/uploadposts/ads/tiktok/reports/tasks` | Create an asynchronous TikTok Ads report task. |
| `get_tiktok_ads_report_task` | `GET /api/uploadposts/ads/tiktok/reports/tasks/{task_id}` | Status of a TikTok Ads report task. |
| `cancel_tiktok_ads_report_task` | `POST /api/uploadposts/ads/tiktok/reports/tasks/{task_id}/cancel` | Cancel a TikTok Ads report task. |
| `download_tiktok_ads_report_task` | `GET /api/uploadposts/ads/tiktok/reports/tasks/{task_id}/download` | Download a TikTok Ads report task. |
| `get_tiktok_ads_video_performance` | `GET /api/uploadposts/ads/tiktok/reports/video-performance` | TikTok Ads in-second video performance. |
| `get_tiktok_ads_reviews` | `GET /api/uploadposts/ads/tiktok/reviews` | TikTok Ads review info (why an ad was rejected). |
| `appeal_tiktok_ads_review` | `POST /api/uploadposts/ads/tiktok/reviews/appeal` | Appeal a TikTok Ads review rejection. |
| `get_tiktok_ads_search_keyword_ideas` | `GET /api/uploadposts/ads/tiktok/search-keywords/ideas` | TikTok Search Ads keyword ideas. |
| `recommend_tiktok_ads_search_keywords` | `GET /api/uploadposts/ads/tiktok/search-keywords/recommendations` | Recommended TikTok Search Ads keywords. |
| `list_tiktok_ads_series` | `GET /api/uploadposts/ads/tiktok/series` | TikTok series of an identity. |
| `list_tiktok_ads_smart_creative` | `GET /api/uploadposts/ads/tiktok/smart-creative` | Get Smart Creative materials. |
| `create_tiktok_ads_smart_creative` | `POST /api/uploadposts/ads/tiktok/smart-creative` | Create Smart Creative ads. |
| `update_tiktok_ads_smart_creative` | `PATCH /api/uploadposts/ads/tiktok/smart-creative` | Update Smart Creative materials. |
| `update_tiktok_ads_smart_creative_material_status` | `POST /api/uploadposts/ads/tiktok/smart-creative/materials/status` | Enable or disable a Smart Creative material. |
| `list_tiktok_ads_smart_plus_adgroups` | `GET /api/uploadposts/ads/tiktok/smart-plus/adgroups` | List Upgraded Smart+ ad groups. |
| `create_tiktok_ads_smart_plus_adgroup` | `POST /api/uploadposts/ads/tiktok/smart-plus/adgroups` | Create an Upgraded Smart+ ad group. |
| `update_tiktok_ads_smart_plus_adgroup_budgets` | `POST /api/uploadposts/ads/tiktok/smart-plus/adgroups/budgets` | Update the budgets of Upgraded Smart+ ad groups. |
| `update_tiktok_ads_smart_plus_adgroup` | `PATCH /api/uploadposts/ads/tiktok/smart-plus/adgroups/{adgroup_id}` | Update an Upgraded Smart+ ad group. |
| `delete_tiktok_ads_smart_plus_adgroup` | `POST /api/uploadposts/ads/tiktok/smart-plus/adgroups/{adgroup_id}/delete` | Delete an Upgraded Smart+ ad group. |
| `pause_tiktok_ads_smart_plus_adgroup` | `POST /api/uploadposts/ads/tiktok/smart-plus/adgroups/{adgroup_id}/pause` | Pause an Upgraded Smart+ ad group. |
| `resume_tiktok_ads_smart_plus_adgroup` | `POST /api/uploadposts/ads/tiktok/smart-plus/adgroups/{adgroup_id}/resume` | Resume an Upgraded Smart+ ad group. |
| `list_tiktok_ads_smart_plus_ads` | `GET /api/uploadposts/ads/tiktok/smart-plus/ads` | List Upgraded Smart+ ads. |
| `create_tiktok_ads_smart_plus_ad` | `POST /api/uploadposts/ads/tiktok/smart-plus/ads` | Create an Upgraded Smart+ ad. |
| `preview_tiktok_ads_smart_plus_ad` | `POST /api/uploadposts/ads/tiktok/smart-plus/ads/preview` | Preview an Upgraded Smart+ ad. |
| `update_tiktok_ads_smart_plus_ad` | `PATCH /api/uploadposts/ads/tiktok/smart-plus/ads/{ad_id}` | Update an Upgraded Smart+ ad. |
| `list_tiktok_ads_smart_plus_ad_creatives` | `GET /api/uploadposts/ads/tiktok/smart-plus/ads/{ad_id}/creatives` | List the creatives of an Upgraded Smart+ ad. |
| `update_tiktok_ads_smart_plus_ad_creatives_status` | `POST /api/uploadposts/ads/tiktok/smart-plus/ads/{ad_id}/creatives/status` | Enable or disable creatives of an Upgraded Smart+ ad. |
| `delete_tiktok_ads_smart_plus_ad` | `POST /api/uploadposts/ads/tiktok/smart-plus/ads/{ad_id}/delete` | Delete an Upgraded Smart+ ad. |
| `pause_tiktok_ads_smart_plus_ad` | `POST /api/uploadposts/ads/tiktok/smart-plus/ads/{ad_id}/pause` | Pause an Upgraded Smart+ ad. |
| `resume_tiktok_ads_smart_plus_ad` | `POST /api/uploadposts/ads/tiktok/smart-plus/ads/{ad_id}/resume` | Resume an Upgraded Smart+ ad. |
| `list_tiktok_ads_smart_plus_campaigns` | `GET /api/uploadposts/ads/tiktok/smart-plus/campaigns` | List Upgraded Smart+ campaigns. |
| `create_tiktok_ads_smart_plus_campaign` | `POST /api/uploadposts/ads/tiktok/smart-plus/campaigns` | Create an Upgraded Smart+ campaign. |
| `update_tiktok_ads_smart_plus_campaign` | `PATCH /api/uploadposts/ads/tiktok/smart-plus/campaigns/{campaign_id}` | Update an Upgraded Smart+ campaign. |
| `copy_tiktok_ads_smart_plus_campaign` | `POST /api/uploadposts/ads/tiktok/smart-plus/campaigns/{campaign_id}/copy` | Copy an Upgraded Smart+ campaign (asynchronous). |
| `delete_tiktok_ads_smart_plus_campaign` | `POST /api/uploadposts/ads/tiktok/smart-plus/campaigns/{campaign_id}/delete` | Delete an Upgraded Smart+ campaign. |
| `pause_tiktok_ads_smart_plus_campaign` | `POST /api/uploadposts/ads/tiktok/smart-plus/campaigns/{campaign_id}/pause` | Pause an Upgraded Smart+ campaign. |
| `resume_tiktok_ads_smart_plus_campaign` | `POST /api/uploadposts/ads/tiktok/smart-plus/campaigns/{campaign_id}/resume` | Resume an Upgraded Smart+ campaign. |
| `get_tiktok_ads_smart_plus_copy_task` | `GET /api/uploadposts/ads/tiktok/smart-plus/copy-tasks/{task_id}` | Get an Upgraded Smart+ campaign copy task. |
| `get_tiktok_ads_smart_plus_quota` | `GET /api/uploadposts/ads/tiktok/smart-plus/quota` | Get the Upgraded Smart+ campaign quota. |
| `list_tiktok_ads_smart_plus_recommended_creatives` | `GET /api/uploadposts/ads/tiktok/smart-plus/recommended-creatives` | Recommended creatives for an Upgraded Smart+ ad group. |
| `list_tiktok_ads_smart_plus_value_rule_sets` | `GET /api/uploadposts/ads/tiktok/smart-plus/value-rules` | List value rule sets. |
| `save_tiktok_ads_smart_plus_value_rule_set` | `POST /api/uploadposts/ads/tiktok/smart-plus/value-rules` | Create, update or delete a value rule set. |
| `unbind_tiktok_ads_spark_post` | `POST /api/uploadposts/ads/tiktok/spark/posts/unbind` | Unbind a TikTok Spark Ads post. |
| `create_tiktok_ads_split_test` | `POST /api/uploadposts/ads/tiktok/split-tests` | Create a TikTok split test. |
| `update_tiktok_ads_split_test` | `PATCH /api/uploadposts/ads/tiktok/split-tests/{split_test_id}` | Update the schedule of a TikTok split test. |
| `end_tiktok_ads_split_test` | `POST /api/uploadposts/ads/tiktok/split-tests/{split_test_id}/end` | End a TikTok split test. |
| `promote_tiktok_ads_split_test` | `POST /api/uploadposts/ads/tiktok/split-tests/{split_test_id}/promote` | Promote the winner of a TikTok split test. |
| `get_tiktok_ads_split_test_results` | `GET /api/uploadposts/ads/tiktok/split-tests/{split_test_id}/results` | Results of a TikTok split test. |
| `get_tiktok_ads_url_validation` | `GET /api/uploadposts/ads/tiktok/url-validation` | Validate a URL. |
| `get_tiktok_ads_vbo_status` | `GET /api/uploadposts/ads/tiktok/vbo-status` | Value-Based Optimization eligibility. |
| `apply_tiktok_ads_audience` | `POST /api/uploadposts/ads/tiktok/audiences/apply` | Apply a TikTok audience to ad groups. |
| `get_tiktok_ads_audience_apply_log` | `GET /api/uploadposts/ads/tiktok/audiences/apply-log` | Get the application log of TikTok audiences. |
| `get_tiktok_ads_audience_insights` | `POST /api/uploadposts/ads/tiktok/audiences/insights` | Get TikTok audience insights. |
| `get_tiktok_ads_audience_overlap` | `GET /api/uploadposts/ads/tiktok/audiences/overlap` | Get the overlap of TikTok audiences. |
| `create_tiktok_ads_rule_audience` | `POST /api/uploadposts/ads/tiktok/audiences/rule` | Create a TikTok audience by rule. |
| `segment_tiktok_ads_audience` | `POST /api/uploadposts/ads/tiktok/audiences/segments` | Create or delete a TikTok audience segment. |
| `map_tiktok_ads_audience_segments` | `POST /api/uploadposts/ads/tiktok/audiences/segments/mappings` | Add or remove TikTok audience segment mappings. |
| `get_tiktok_ads_audience` | `GET /api/uploadposts/ads/tiktok/audiences/{custom_audience_id}` | Get a TikTok audience. |
| `update_tiktok_ads_audience` | `PATCH /api/uploadposts/ads/tiktok/audiences/{custom_audience_id}` | Update a TikTok audience. |
| `refresh_tiktok_ads_lookalike_audience` | `POST /api/uploadposts/ads/tiktok/audiences/{custom_audience_id}/refresh` | Refresh a TikTok lookalike audience. |
| `share_tiktok_ads_audience` | `POST /api/uploadposts/ads/tiktok/audiences/{custom_audience_id}/share` | Share a TikTok audience. |
| `get_tiktok_ads_audience_share_log` | `GET /api/uploadposts/ads/tiktok/audiences/{custom_audience_id}/share-log` | Get the sharing log of a TikTok audience. |
| `cancel_tiktok_ads_audience_sharing` | `POST /api/uploadposts/ads/tiktok/audiences/{custom_audience_id}/share/cancel` | Stop sharing a TikTok audience. |
| `suggest_tiktok_ads_bid` | `POST /api/uploadposts/ads/tiktok/bids/suggestion` | Get a suggested TikTok bid. |
| `list_tiktok_ads_catalogs` | `GET /api/uploadposts/ads/tiktok/catalogs` | List TikTok catalogs. |
| `create_tiktok_ads_catalog` | `POST /api/uploadposts/ads/tiktok/catalogs` | Create a TikTok catalog. |
| `get_tiktok_ads_catalog_available_regions` | `GET /api/uploadposts/ads/tiktok/catalogs/available-regions` | Regions available for TikTok catalogs. |
| `get_tiktok_ads_catalog_locations_currencies` | `GET /api/uploadposts/ads/tiktok/catalogs/locations-currencies` | Locations and currencies of TikTok catalogs. |
| `get_tiktok_ads_catalog` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}` | Get a TikTok catalog. |
| `update_tiktok_ads_catalog` | `PATCH /api/uploadposts/ads/tiktok/catalogs/{catalog_id}` | Rename a TikTok catalog. |
| `delete_tiktok_ads_catalog` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/delete` | Delete a TikTok catalog. |
| `get_tiktok_ads_catalog_diagnostics` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/diagnostics` | Product diagnostics of a TikTok catalog. |
| `create_tiktok_ads_catalog_diagnostic_task` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/diagnostics/tasks` | Create a TikTok catalog diagnostics download task. |
| `get_tiktok_ads_catalog_diagnostic_task` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/diagnostics/tasks/{task_id}` | Status of a TikTok catalog diagnostics task. |
| `list_tiktok_ads_catalog_event_sources` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/event-sources` | Event sources bound to a TikTok catalog. |
| `bind_tiktok_ads_catalog_event_source` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/event-sources/bind` | Bind an event source to a TikTok catalog. |
| `get_tiktok_ads_catalog_event_source_issues` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/event-sources/issues` | Event source issues of a TikTok catalog. |
| `get_tiktok_ads_catalog_event_source_metrics` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/event-sources/metrics` | Event trends and match rate of a TikTok catalog. |
| `unbind_tiktok_ads_catalog_event_source` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/event-sources/unbind` | Unbind an event source from a TikTok catalog. |
| `list_tiktok_ads_catalog_feeds` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds` | List the feeds of a TikTok catalog. |
| `create_tiktok_ads_catalog_feed` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds` | Create a TikTok catalog feed. |
| `get_tiktok_ads_catalog_feed` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds/{feed_id}` | Get a TikTok catalog feed. |
| `update_tiktok_ads_catalog_feed` | `PATCH /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds/{feed_id}` | Update a TikTok catalog feed. |
| `delete_tiktok_ads_catalog_feed` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds/{feed_id}/delete` | Delete a TikTok catalog feed. |
| `get_tiktok_ads_catalog_feed_log` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds/{feed_id}/log` | Log of a TikTok catalog feed. |
| `switch_tiktok_ads_catalog_feed_schedule` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/feeds/{feed_id}/schedule` | Turn the schedule of a TikTok catalog feed on or off. |
| `get_tiktok_ads_catalog_trending_categories` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/insights/categories` | Trending TikTok catalog product categories. |
| `get_tiktok_ads_catalog_insight_filters` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/insights/filters` | Filters for TikTok catalog product insights. |
| `get_tiktok_ads_catalog_trending_products` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/insights/products` | Trending TikTok catalog products. |
| `get_tiktok_ads_catalog_lexicon` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/lexicon` | Lexicon of a TikTok catalog. |
| `migrate_tiktok_ads_catalog` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/migrate` | Migrate a TikTok catalog to a Business Center. |
| `get_tiktok_ads_catalog_overview` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/overview` | Overview of a TikTok catalog. |
| `list_tiktok_ads_catalog_products` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/products` | List the products of a TikTok catalog. |
| `upload_tiktok_ads_catalog_products` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/products` | Upload products to a TikTok catalog. |
| `update_tiktok_ads_catalog_products` | `PATCH /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/products` | Update products of a TikTok catalog. |
| `delete_tiktok_ads_catalog_products` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/products/delete` | Remove products from a TikTok catalog. |
| `get_tiktok_ads_catalog_product_log` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/products/log` | Product handling log of a TikTok catalog. |
| `list_tiktok_ads_catalog_sets` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/sets` | List the product sets of a TikTok catalog. |
| `create_tiktok_ads_catalog_set` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/sets` | Create a TikTok product set. |
| `delete_tiktok_ads_catalog_sets` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/sets/delete` | Delete TikTok product sets. |
| `update_tiktok_ads_catalog_set` | `PATCH /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/sets/{set_id}` | Update a TikTok product set. |
| `list_tiktok_ads_catalog_set_products` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/sets/{set_id}/products` | Products in a TikTok product set. |
| `list_tiktok_ads_catalog_video_packages` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/video-packages` | Video packages of a TikTok catalog. |
| `list_tiktok_ads_catalog_videos` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/videos` | List the videos of a TikTok catalog. |
| `upload_tiktok_ads_catalog_videos` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/videos` | Upload videos to a TikTok catalog. |
| `delete_tiktok_ads_catalog_videos` | `POST /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/videos/delete` | Delete videos of a TikTok catalog. |
| `get_tiktok_ads_catalog_video_log` | `GET /api/uploadposts/ads/tiktok/catalogs/{catalog_id}/videos/log` | Video handling log of a TikTok catalog. |
| `list_tiktok_ads_cta_recommendations` | `GET /api/uploadposts/ads/tiktok/creatives/cta-recommendations` | Recommended CTAs. |
| `delete_tiktok_ads_creatives` | `POST /api/uploadposts/ads/tiktok/creatives/delete` | Delete creative assets. |
| `list_tiktok_ads_html_files` | `GET /api/uploadposts/ads/tiktok/creatives/html` | Statuses of HTML end card files. |
| `upload_tiktok_ads_html_file` | `POST /api/uploadposts/ads/tiktok/creatives/html` | Upload an HTML end card. |
| `edit_tiktok_ads_image` | `POST /api/uploadposts/ads/tiktok/creatives/images/edit` | Resize an image. |
| `rename_tiktok_ads_image` | `PATCH /api/uploadposts/ads/tiktok/creatives/images/{image_id}` | Rename a library image. |
| `list_tiktok_ads_music` | `GET /api/uploadposts/ads/tiktok/creatives/music` | List or search music. |
| `upload_tiktok_ads_music` | `POST /api/uploadposts/ads/tiktok/creatives/music` | Upload music. |
| `list_tiktok_ads_playables` | `GET /api/uploadposts/ads/tiktok/creatives/playables` | List playable ads. |
| `upload_tiktok_ads_playable` | `POST /api/uploadposts/ads/tiktok/creatives/playables` | Upload a playable. |
| `delete_tiktok_ads_playable` | `POST /api/uploadposts/ads/tiktok/creatives/playables/delete` | Delete a playable. |
| `save_tiktok_ads_playable` | `POST /api/uploadposts/ads/tiktok/creatives/playables/{playable_id}/save` | Save a playable. |
| `get_tiktok_ads_playable_validation` | `GET /api/uploadposts/ads/tiktok/creatives/playables/{playable_id}/validation` | Validation status of a playable. |
| `list_tiktok_ads_portfolios` | `GET /api/uploadposts/ads/tiktok/creatives/portfolios` | List portfolios and end cards. |
| `create_tiktok_ads_portfolio` | `POST /api/uploadposts/ads/tiktok/creatives/portfolios` | Create a portfolio or end card. |
| `delete_tiktok_ads_portfolios` | `POST /api/uploadposts/ads/tiktok/creatives/portfolios/delete` | Delete portfolios or end cards. |
| `get_tiktok_ads_portfolio` | `GET /api/uploadposts/ads/tiktok/creatives/portfolios/{creative_portfolio_id}` | Get a portfolio or end card. |
| `create_tiktok_ads_pre_review_task` | `POST /api/uploadposts/ads/tiktok/creatives/pre-review` | Create a creative pre-review task. |
| `get_tiktok_ads_pre_review_task` | `GET /api/uploadposts/ads/tiktok/creatives/pre-review/{task_id}` | Creative pre-review result. |
| `preview_tiktok_ads_creative` | `POST /api/uploadposts/ads/tiktok/creatives/preview` | Preview an ad or creative. |
| `share_tiktok_ads_creatives` | `POST /api/uploadposts/ads/tiktok/creatives/share` | Share creative assets. |
| `create_tiktok_ads_smart_fix_tasks` | `POST /api/uploadposts/ads/tiktok/creatives/smart-fix` | Create Smart Fix tasks. |
| `get_tiktok_ads_smart_fix_task` | `GET /api/uploadposts/ads/tiktok/creatives/smart-fix/{task_id}` | Smart Fix task result. |
| `generate_tiktok_ads_smart_text` | `POST /api/uploadposts/ads/tiktok/creatives/smart-text` | Smart Text recommendations. |
| `send_tiktok_ads_smart_text_feedback` | `POST /api/uploadposts/ads/tiktok/creatives/smart-text/feedback` | Smart Text feedback. |
| `rename_tiktok_ads_video` | `PATCH /api/uploadposts/ads/tiktok/creatives/videos/{video_id}` | Rename a library video. |
| `list_tiktok_ads_video_thumbnails` | `GET /api/uploadposts/ads/tiktok/creatives/videos/{video_id}/thumbnails` | Suggested thumbnails of a video. |
| `list_tiktok_ads_trending_hashtags` | `GET /api/uploadposts/ads/tiktok/discovery/hashtags` | Popular hashtags. |
| `list_tiktok_ads_hashtag_videos` | `GET /api/uploadposts/ads/tiktok/discovery/hashtags/videos` | Trending videos of hashtags. |
| `get_tiktok_ads_hashtag` | `GET /api/uploadposts/ads/tiktok/discovery/hashtags/{hashtag_id}` | Details of a popular hashtag. |
| `upload_tiktok_ads_file` | `POST /api/uploadposts/ads/tiktok/files` | Upload a file. |
| `finish_tiktok_ads_chunked_upload` | `POST /api/uploadposts/ads/tiktok/files/chunked/finish` | Finish a chunked upload. |
| `start_tiktok_ads_chunked_upload` | `POST /api/uploadposts/ads/tiktok/files/chunked/start` | Start a chunked upload. |
| `transfer_tiktok_ads_file_chunk` | `POST /api/uploadposts/ads/tiktok/files/chunked/transfer` | Send a file chunk. |
| `check_tiktok_ads_file_names` | `GET /api/uploadposts/ads/tiktok/files/name-check` | Check file names. |
| `list_tiktok_ads_gmv_max_campaigns` | `GET /api/uploadposts/ads/tiktok/gmv-max/campaigns` | List TikTok GMV Max campaigns. |
| `create_tiktok_ads_gmv_max_campaign` | `POST /api/uploadposts/ads/tiktok/gmv-max/campaigns` | Create a TikTok GMV Max campaign. |
| `get_tiktok_ads_gmv_max_campaign` | `GET /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}` | Get a TikTok GMV Max campaign. |
| `update_tiktok_ads_gmv_max_campaign` | `PATCH /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}` | Update a TikTok GMV Max campaign. |
| `update_tiktok_ads_gmv_max_creatives` | `POST /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}/creatives` | Remove or add back creatives of a TikTok GMV Max campaign. |
| `delete_tiktok_ads_gmv_max_campaign` | `POST /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}/delete` | Delete a TikTok GMV Max campaign. |
| `pause_tiktok_ads_gmv_max_campaign` | `POST /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}/pause` | Pause a TikTok GMV Max campaign. |
| `resume_tiktok_ads_gmv_max_campaign` | `POST /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}/resume` | Resume a TikTok GMV Max campaign. |
| `list_tiktok_ads_gmv_max_sessions` | `GET /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}/sessions` | List the sessions of a TikTok GMV Max campaign. |
| `create_tiktok_ads_gmv_max_session` | `POST /api/uploadposts/ads/tiktok/gmv-max/campaigns/{campaign_id}/sessions` | Create a TikTok GMV Max session. |
| `create_tiktok_ads_gmv_max_custom_posts` | `POST /api/uploadposts/ads/tiktok/gmv-max/custom-posts` | Create shop-level customized TikTok posts. |
| `get_tiktok_ads_gmv_max_post_anchors` | `POST /api/uploadposts/ads/tiktok/gmv-max/custom-posts/anchors` | Get product links of customized TikTok posts. |
| `delete_tiktok_ads_gmv_max_custom_posts` | `POST /api/uploadposts/ads/tiktok/gmv-max/custom-posts/delete` | Delete customized TikTok posts. |
| `list_tiktok_ads_gmv_max_custom_posts` | `POST /api/uploadposts/ads/tiktok/gmv-max/custom-posts/list` | List customized TikTok posts. |
| `get_tiktok_ads_gmv_max_exclusive_authorization` | `GET /api/uploadposts/ads/tiktok/gmv-max/exclusive-authorization` | Get the TikTok Shop exclusive authorization of the ad account. |
| `grant_tiktok_ads_gmv_max_exclusive_authorization` | `POST /api/uploadposts/ads/tiktok/gmv-max/exclusive-authorization` | Grant the ad account exclusive GMV Max authorization for a TikTok Shop. |
| `list_tiktok_ads_gmv_max_identities` | `GET /api/uploadposts/ads/tiktok/gmv-max/identities` | List identities for TikTok GMV Max. |
| `list_tiktok_ads_gmv_max_occupancy` | `GET /api/uploadposts/ads/tiktok/gmv-max/occupancy` | Check TikTok Shopping Ads using identities or products. |
| `get_tiktok_ads_gmv_max_recommendation` | `GET /api/uploadposts/ads/tiktok/gmv-max/recommendation` | Get the recommended TikTok GMV Max ROI target and budget. |
| `delete_tiktok_ads_gmv_max_session` | `POST /api/uploadposts/ads/tiktok/gmv-max/sessions/delete` | Delete a TikTok GMV Max session. |
| `get_tiktok_ads_gmv_max_session` | `GET /api/uploadposts/ads/tiktok/gmv-max/sessions/{session_id}` | Get a TikTok GMV Max session. |
| `update_tiktok_ads_gmv_max_session` | `PATCH /api/uploadposts/ads/tiktok/gmv-max/sessions/{session_id}` | Update a TikTok GMV Max session. |
| `list_tiktok_ads_gmv_max_stores` | `GET /api/uploadposts/ads/tiktok/gmv-max/stores` | List TikTok Shops for GMV Max. |
| `check_tiktok_ads_gmv_max_store` | `GET /api/uploadposts/ads/tiktok/gmv-max/stores/availability` | Check a TikTok Shop for Product GMV Max. |
| `list_tiktok_ads_gmv_max_videos` | `GET /api/uploadposts/ads/tiktok/gmv-max/videos` | List posts for a TikTok Product GMV Max campaign. |
| `list_tiktok_ads_instant_pages` | `GET /api/uploadposts/ads/tiktok/instant-pages` | List Instant Pages. |
| `get_tiktok_ads_open_url` | `GET /api/uploadposts/ads/tiktok/open-url` | Get a TikTok in-app link. |
| `list_tiktok_ads_phone_region_codes` | `GET /api/uploadposts/ads/tiktok/phone-region-codes` | List TikTok phone region codes. |
| `list_tiktok_ads_saved_audiences` | `GET /api/uploadposts/ads/tiktok/saved-audiences` | List TikTok Saved Audiences. |
| `create_tiktok_ads_saved_audience` | `POST /api/uploadposts/ads/tiktok/saved-audiences` | Create a TikTok Saved Audience. |
| `delete_tiktok_ads_saved_audiences` | `POST /api/uploadposts/ads/tiktok/saved-audiences/delete` | Delete TikTok Saved Audiences. |
| `list_tiktok_ads_showcase_identities` | `GET /api/uploadposts/ads/tiktok/showcase/identities` | List identities with a TikTok Showcase. |
| `list_tiktok_ads_showcase_products` | `GET /api/uploadposts/ads/tiktok/showcase/products` | List the products of a TikTok Showcase. |
| `list_tiktok_ads_showcase_regions` | `GET /api/uploadposts/ads/tiktok/showcase/regions` | List the regions of a TikTok Showcase. |
| `list_tiktok_ads_stores` | `GET /api/uploadposts/ads/tiktok/stores` | List TikTok Shops of the ad account. |
| `list_tiktok_ads_store_products` | `GET /api/uploadposts/ads/tiktok/stores/{store_id}/products` | List the products of a TikTok Shop. |
| `list_tiktok_ads_action_categories` | `GET /api/uploadposts/ads/tiktok/targeting/actions` | List TikTok action categories. |
| `list_tiktok_ads_carriers` | `GET /api/uploadposts/ads/tiktok/targeting/carriers` | List TikTok targetable carriers. |
| `list_tiktok_ads_content_exclusions` | `GET /api/uploadposts/ads/tiktok/targeting/content-exclusions` | List TikTok content exclusion categories. |
| `get_tiktok_ads_content_exclusions` | `GET /api/uploadposts/ads/tiktok/targeting/content-exclusions/info` | Get TikTok content exclusion categories by id. |
| `list_tiktok_ads_contextual_tags` | `GET /api/uploadposts/ads/tiktok/targeting/contextual-tags` | List TikTok contextual tags. |
| `get_tiktok_ads_contextual_tags` | `GET /api/uploadposts/ads/tiktok/targeting/contextual-tags/info` | Get TikTok contextual tags by id. |
| `list_tiktok_ads_device_models` | `GET /api/uploadposts/ads/tiktok/targeting/device-models` | List TikTok targetable device models. |
| `list_tiktok_ads_targeting_hashtags` | `GET /api/uploadposts/ads/tiktok/targeting/hashtags` | Search or get TikTok targeting hashtags. |
| `list_tiktok_ads_interest_keywords` | `GET /api/uploadposts/ads/tiktok/targeting/interest-keywords` | Search or get TikTok additional interest categories. |
| `list_tiktok_ads_isps` | `GET /api/uploadposts/ads/tiktok/targeting/isps` | List TikTok targetable internet service providers. |
| `list_tiktok_ads_targeting_languages` | `GET /api/uploadposts/ads/tiktok/targeting/languages` | List TikTok targeting languages. |
| `get_tiktok_ads_location_targeting_info` | `POST /api/uploadposts/ads/tiktok/targeting/locations/info` | Get TikTok location targeting tags by id. |
| `search_tiktok_ads_location_targeting` | `POST /api/uploadposts/ads/tiktok/targeting/locations/search` | Search TikTok location targeting tags. |
| `list_tiktok_ads_os_versions` | `GET /api/uploadposts/ads/tiktok/targeting/os-versions` | List TikTok targetable OS versions. |
| `recommend_tiktok_ads_targeting_categories` | `POST /api/uploadposts/ads/tiktok/targeting/recommendations` | Get recommended TikTok targeting categories. |
| `list_tiktok_ads_targeting_regions` | `GET /api/uploadposts/ads/tiktok/targeting/regions` | List TikTok targetable regions. |
| `search_tiktok_ads_targeting` | `GET /api/uploadposts/ads/tiktok/targeting/search` | Search TikTok interest and behavior targeting. |
| `list_tiktok_ads_timezones` | `GET /api/uploadposts/ads/tiktok/timezones` | List TikTok time zones. |
| `get_tiktok_ads_account_balance` | `GET /api/uploadposts/ads/tiktok/account/balance` | Balance and budget of the TikTok ad account. |
| `list_tiktok_ads_account_transactions` | `GET /api/uploadposts/ads/tiktok/account/transactions` | Transactions of the TikTok ad account. |
| `list_tiktok_ads_ad_network_audience_packages` | `GET /api/uploadposts/ads/tiktok/ad-network/audience-packages` | TikTok Ad Network audience packages. |
| `get_tiktok_ads_ad_network_block_list` | `GET /api/uploadposts/ads/tiktok/ad-network/block-list` | TikTok Ad Network block list. |
| `update_tiktok_ads_ad_network_block_list` | `PATCH /api/uploadposts/ads/tiktok/ad-network/block-list` | Update the TikTok Ad Network block list. |
| `get_tiktok_ads_asset_binding_quota` | `GET /api/uploadposts/ads/tiktok/assets/binding-quota` | Get the TikTok binding quota of an asset. |
| `list_tiktok_ads_business_centers` | `GET /api/uploadposts/ads/tiktok/business-centers` | Business Centers of the connection. |
| `create_tiktok_ads_business_center_access_request` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/access-requests` | Request access to TikTok ad accounts from a Business Center. |
| `get_tiktok_ads_business_center_activity_log` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/activity-log` | Business Center activity log. |
| `get_tiktok_ads_business_center_advertiser_attributes` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/advertiser-attributes` | Currencies and registration areas for ad accounts. |
| `create_tiktok_ads_business_center_advertiser` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/advertisers` | Create a TikTok ad account in a Business Center. |
| `disable_tiktok_ads_business_center_advertiser` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/advertisers/{target_advertiser_id}/disable` | Disable a TikTok ad account of a Business Center. |
| `list_tiktok_ads_business_center_asset_groups` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/asset-groups` | List TikTok asset groups. |
| `create_tiktok_ads_business_center_asset_group` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/asset-groups` | Create a TikTok asset group. |
| `delete_tiktok_ads_business_center_asset_groups` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/asset-groups/delete` | Delete TikTok asset groups. |
| `get_tiktok_ads_business_center_asset_group` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/asset-groups/{asset_group_id}` | Get a TikTok asset group. |
| `update_tiktok_ads_business_center_asset_group` | `PATCH /api/uploadposts/ads/tiktok/business-centers/{bc_id}/asset-groups/{asset_group_id}` | Update a TikTok asset group. |
| `list_tiktok_ads_business_center_assets` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets` | List TikTok Business Center assets. |
| `list_tiktok_ads_business_center_admin_assets` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets/admin` | List TikTok Business Center assets as admin. |
| `assign_tiktok_ads_business_center_asset` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets/assign` | Assign a TikTok Business Center asset to a member. |
| `delete_tiktok_ads_business_center_assets` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets/delete` | Delete TikTok assets from a Business Center. |
| `list_tiktok_ads_business_center_asset_members` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets/members` | List the members of a TikTok Business Center asset. |
| `list_tiktok_ads_business_center_asset_partners` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets/partners` | List the partners of a TikTok Business Center asset. |
| `unassign_tiktok_ads_business_center_asset` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/assets/unassign` | Unassign a TikTok Business Center asset from a member. |
| `get_tiktok_ads_business_center_balance` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/balance` | Business Center balance. |
| `list_tiktok_ads_business_center_billing_groups` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/billing-groups` | List TikTok billing groups. |
| `create_tiktok_ads_business_center_billing_group` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/billing-groups` | Create a TikTok billing group. |
| `update_tiktok_ads_business_center_billing_group` | `PATCH /api/uploadposts/ads/tiktok/business-centers/{bc_id}/billing-groups/{billing_group_id}` | Update a TikTok billing group. |
| `list_tiktok_ads_business_center_billing_group_advertisers` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/billing-groups/{billing_group_id}/advertisers` | List the ad accounts of a TikTok billing group. |
| `list_tiktok_ads_ad_account_budget_changes` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/budget-changes` | Budget change history of the ad account. |
| `upload_tiktok_ads_business_center_certificate` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/certificates` | Upload a TikTok business certificate. |
| `list_tiktok_ads_business_center_costs` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/costs` | Business Center costs. |
| `list_tiktok_ads_business_center_industries` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/industries` | List TikTok industries for new ad accounts. |
| `list_tiktok_ads_business_center_invoice_tasks` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/invoice-tasks` | Invoice download tasks. |
| `create_tiktok_ads_business_center_invoice_task` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/invoice-tasks` | Create an invoice download task. |
| `get_tiktok_ads_business_center_invoice_task` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/invoice-tasks/{task_id}` | Invoice download task. |
| `list_tiktok_ads_business_center_invoices` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/invoices` | Business Center invoices. |
| `get_tiktok_ads_business_center_unpaid_amount` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/invoices/unpaid` | Unpaid amount of a Business Center. |
| `download_tiktok_ads_business_center_invoice` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/invoices/{invoice_id}/download` | Download a Business Center invoice. |
| `list_tiktok_ads_business_center_members` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/members` | List TikTok Business Center members. |
| `update_tiktok_ads_business_center_member` | `PATCH /api/uploadposts/ads/tiktok/business-centers/{bc_id}/members` | Update a TikTok Business Center member. |
| `delete_tiktok_ads_business_center_member` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/members/delete` | Delete a TikTok Business Center member. |
| `invite_tiktok_ads_business_center_members` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/members/invite` | Invite members to a TikTok Business Center. |
| `create_tiktok_ads_business_center_organization_account` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/organization-accounts` | Create a TikTok Organization Account. |
| `list_tiktok_ads_business_center_partners` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/partners` | List TikTok Business Center partners. |
| `add_tiktok_ads_business_center_partner` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/partners` | Add a TikTok Business Center partner. |
| `delete_tiktok_ads_business_center_partner_assets` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/partners/assets/delete` | Stop sharing TikTok assets with a partner. |
| `delete_tiktok_ads_business_center_partner` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/partners/delete` | Delete a TikTok Business Center partner. |
| `list_tiktok_ads_business_center_partner_assets` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/partners/{partner_id}/assets` | List the assets of a TikTok partner. |
| `list_tiktok_ads_business_center_pixel_links` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/pixels/links` | List ad accounts linked to a TikTok pixel. |
| `update_tiktok_ads_business_center_pixel_links` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/pixels/links` | Link or unlink a TikTok pixel and ad accounts. |
| `transfer_tiktok_ads_business_center_pixel` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/pixels/transfer` | Transfer a TikTok pixel to a Business Center. |
| `list_tiktok_ads_business_center_qualifications` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/qualifications` | List TikTok qualifications of a Business Center. |
| `list_tiktok_ads_business_center_tiktok_account_advertisers` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/tiktok-accounts/advertisers` | List ad accounts linked to a TikTok account. |
| `assign_tiktok_ads_business_center_tiktok_account_advertiser` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/tiktok-accounts/advertisers/assign` | Link a TikTok account to an ad account. |
| `unassign_tiktok_ads_business_center_tiktok_account_advertiser` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/tiktok-accounts/advertisers/unassign` | Unlink a TikTok account from an ad account. |
| `get_tiktok_ads_business_center_tiktok_account_authorization_url` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/tiktok-accounts/authorization-url` | Get a TikTok account ad delivery authorization URL. |
| `link_tiktok_ads_business_center_tiktok_account` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/tiktok-accounts/link` | Request to link a TikTok account to a Business Center. |
| `unlink_tiktok_ads_business_center_tiktok_account` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/tiktok-accounts/unlink` | Unlink a TikTok account from a Business Center. |
| `list_tiktok_ads_business_center_transactions` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/transactions` | Business Center transactions. |
| `transfer_tiktok_ads_business_center_funds` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/transfer` | Business Center payment. |
| `check_tiktok_ads_business_center_unionpay` | `GET /api/uploadposts/ads/tiktok/business-centers/{bc_id}/unionpay/check` | Check TikTok UnionPay verification requirement. |
| `submit_tiktok_ads_business_center_unionpay` | `POST /api/uploadposts/ads/tiktok/business-centers/{bc_id}/unionpay/submit` | Submit TikTok UnionPay verification. |
| `get_tiktok_ads_terms` | `GET /api/uploadposts/ads/tiktok/terms` | TikTok Terms text. |
| `sign_tiktok_ads_terms` | `POST /api/uploadposts/ads/tiktok/terms/sign` | Sign TikTok Terms for the ad account. |
| `get_tiktok_ads_terms_status` | `GET /api/uploadposts/ads/tiktok/terms/status` | Whether the ad account signed TikTok Terms. |
| `get_tiktok_ads_user` | `GET /api/uploadposts/ads/tiktok/user` | TikTok for Business user of the connection. |
| `list_tiktok_ads_blocked_words` | `GET /api/uploadposts/ads/tiktok/blocked-words` | List TikTok blocked words. |
| `create_tiktok_ads_blocked_words` | `POST /api/uploadposts/ads/tiktok/blocked-words` | Add TikTok blocked words. |
| `update_tiktok_ads_blocked_word` | `PATCH /api/uploadposts/ads/tiktok/blocked-words` | Replace a TikTok blocked word. |
| `check_tiktok_ads_blocked_words` | `GET /api/uploadposts/ads/tiktok/blocked-words/check` | Check whether words are blocked on TikTok. |
| `delete_tiktok_ads_blocked_words` | `POST /api/uploadposts/ads/tiktok/blocked-words/delete` | Delete TikTok blocked words. |
| `create_tiktok_ads_blocked_word_export` | `POST /api/uploadposts/ads/tiktok/blocked-words/exports` | Export TikTok blocked words. |
| `get_tiktok_ads_blocked_word_export` | `GET /api/uploadposts/ads/tiktok/blocked-words/exports/{task_id}` | Status of a TikTok blocked word export. |
| `download_tiktok_ads_blocked_word_export` | `GET /api/uploadposts/ads/tiktok/blocked-words/exports/{task_id}/download` | Download exported TikTok blocked words. |
| `list_tiktok_ads_ad_comments` | `GET /api/uploadposts/ads/tiktok/comments` | List comments on TikTok ads. |
| `delete_tiktok_ads_ad_comment` | `POST /api/uploadposts/ads/tiktok/comments/delete` | Delete a comment on a TikTok ad. |
| `create_tiktok_ads_ad_comment_export` | `POST /api/uploadposts/ads/tiktok/comments/exports` | Export comments on TikTok ads. |
| `get_tiktok_ads_ad_comment_export` | `GET /api/uploadposts/ads/tiktok/comments/exports/{task_id}` | Status of a TikTok comment export. |
| `download_tiktok_ads_ad_comment_export` | `GET /api/uploadposts/ads/tiktok/comments/exports/{task_id}/download` | Download exported TikTok ad comments. |
| `list_tiktok_ads_related_ad_comments` | `GET /api/uploadposts/ads/tiktok/comments/related` | Related comments of a TikTok ad comment. |
| `reply_tiktok_ads_to_ad_comment` | `POST /api/uploadposts/ads/tiktok/comments/reply` | Reply to a comment on a TikTok ad. |
| `update_tiktok_ads_ad_comment_status` | `POST /api/uploadposts/ads/tiktok/comments/status` | Hide or show comments on TikTok ads. |
| `list_tiktok_ads_lead_form_libraries` | `GET /api/uploadposts/ads/tiktok/lead-forms/libraries` | List TikTok lead form libraries. |
| `transfer_tiktok_ads_leads_to_business_center` | `POST /api/uploadposts/ads/tiktok/lead-forms/libraries/transfer` | Migrate the leads of a TikTok ad account to a Business Center. |
| `get_tiktok_ads_lead_form_fields` | `GET /api/uploadposts/ads/tiktok/lead-forms/{page_id}/fields` | Fields of a TikTok Instant Form. |
| `get_tiktok_ads_lead` | `GET /api/uploadposts/ads/tiktok/leads` | Get a TikTok Instant Form or direct message lead. |
| `get_tiktok_ads_lead_fields` | `GET /api/uploadposts/ads/tiktok/leads/fields` | Fields of TikTok Instant Form or direct message leads. |
| `create_tiktok_ads_lead_download_task` | `POST /api/uploadposts/ads/tiktok/leads/tasks` | Create a TikTok lead download task. |
| `get_tiktok_ads_lead_download_task` | `GET /api/uploadposts/ads/tiktok/leads/tasks/{task_id}` | Status of a TikTok lead download task. |
| `download_tiktok_ads_leads` | `GET /api/uploadposts/ads/tiktok/leads/tasks/{task_id}/download` | Download TikTok leads. |
| `get_tiktok_ads_test_lead` | `GET /api/uploadposts/ads/tiktok/leads/test` | Get a TikTok test lead. |
| `create_tiktok_ads_test_lead` | `POST /api/uploadposts/ads/tiktok/leads/test` | Create a TikTok test lead. |
| `delete_tiktok_ads_test_lead` | `POST /api/uploadposts/ads/tiktok/leads/test/delete` | Delete a TikTok test lead. |
| `list_tiktok_ads_rules` | `GET /api/uploadposts/ads/tiktok/rules` | List TikTok automated rules. |
| `create_tiktok_ads_rules` | `POST /api/uploadposts/ads/tiktok/rules` | Create TikTok automated rules. |
| `update_tiktok_ads_rules` | `PATCH /api/uploadposts/ads/tiktok/rules` | Update TikTok automated rules. |
| `bind_tiktok_ads_rules` | `POST /api/uploadposts/ads/tiktok/rules/bind` | Bind or unbind objects to TikTok automated rules. |
| `list_tiktok_ads_rule_results` | `GET /api/uploadposts/ads/tiktok/rules/results` | Results of TikTok automated rules. |
| `get_tiktok_ads_rule_result` | `GET /api/uploadposts/ads/tiktok/rules/results/{result_id}` | Details of a TikTok automated rule run. |
| `update_tiktok_ads_rule_status` | `POST /api/uploadposts/ads/tiktok/rules/status` | Turn TikTok automated rules on or off, or delete them. |
| `list_tiktok_ads_welcome_messages` | `GET /api/uploadposts/ads/tiktok/welcome-messages` | List TikTok welcome messages. |
| `create_tiktok_ads_welcome_message` | `POST /api/uploadposts/ads/tiktok/welcome-messages` | Create a TikTok welcome message. |

### Phone Numbers

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `get_phone_numbers_config` | `GET /api/uploadposts/phone-numbers/config` | Phone numbers: availability for this account. |
| `list_phone_number_countries` | `GET /api/uploadposts/phone-numbers/countries` | Countries and prices of phone numbers. |
| `search_available_phone_numbers` | `GET /api/uploadposts/phone-numbers/available` | Search numbers to buy. |
| `purchase_phone_number` | `POST /api/uploadposts/phone-numbers/purchase` | Buy a phone number. |
| `get_phone_number_kyc_fields` | `GET /api/uploadposts/phone-numbers/kyc` | Identity fields a country needs. |
| `submit_phone_number_kyc` | `POST /api/uploadposts/phone-numbers/kyc` | Send identity documents and buy. |
| `list_phone_numbers` | `GET /api/uploadposts/phone-numbers` | List phone numbers. |
| `get_phone_number` | `GET /api/uploadposts/phone-numbers/{number_id}` | Get a phone number. |
| `release_phone_number` | `DELETE /api/uploadposts/phone-numbers/{number_id}` | Release a phone number. |
| `update_phone_number_voice` | `PATCH /api/uploadposts/phone-numbers/{number_id}/voice` | Call settings of a number. |
| `send_phone_number_sms` | `POST /api/uploadposts/phone-numbers/{number_id}/sms` | Send an SMS. |
| `list_phone_number_messages` | `GET /api/uploadposts/phone-numbers/{number_id}/messages` | SMS of a number. |
| `list_phone_number_calls` | `GET /api/uploadposts/phone-numbers/{number_id}/calls` | Calls and voicemails of a number. |
| `list_phone_number_codes` | `GET /api/uploadposts/phone-numbers/{number_id}/codes` | Verification codes received. |
| `prepare_phone_number_whatsapp` | `POST /api/uploadposts/phone-numbers/{number_id}/whatsapp/prepare` | Get ready to receive the WhatsApp code. |
| `get_phone_number_port_out_info` | `GET /api/uploadposts/phone-numbers/{number_id}/port-out` | Move a number to another carrier. |
| `get_phone_numbers_usage` | `GET /api/uploadposts/phone-numbers/usage` | Phone usage and charges. |
| `get_phone_number_kyc_remediation` | `GET /api/uploadposts/phone-numbers/{number_id}/remediate` | Why the identity review declined a number. |
| `remediate_phone_number_kyc` | `POST /api/uploadposts/phone-numbers/{number_id}/remediate` | Fix a declined identity review. |
| `reply_phone_number_kyc_reviewer` | `POST /api/uploadposts/phone-numbers/{number_id}/remediate/reply` | Reply to the identity reviewer. |
| `list_phone_number_kyc_links` | `GET /api/uploadposts/phone-numbers/kyc/share` | List shareable KYC links. |
| `create_phone_number_kyc_link` | `POST /api/uploadposts/phone-numbers/kyc/share` | Shareable KYC link for an end user. |
| `revoke_phone_number_kyc_link` | `DELETE /api/uploadposts/phone-numbers/kyc/share/{link_id}` | Revoke a shareable KYC link. |

### Pinterest Ads

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `start_pinterest_ads_connection` | `POST /api/uploadposts/ads/pinterest/connect` | Start connecting a Pinterest ad account. |
| `list_pinterest_ads_grant_accounts` | `GET /api/uploadposts/ads/pinterest/grants/{grant_id}/ad-accounts` | List the ad accounts an ads authorization reaches. |
| `list_pinterest_ads_accounts` | `GET /api/uploadposts/ads/pinterest/accounts` | List connected Pinterest ad accounts. |
| `connect_pinterest_ads_account` | `POST /api/uploadposts/ads/pinterest/accounts` | Connect one Pinterest ad account. |
| `disconnect_pinterest_ads_account` | `DELETE /api/uploadposts/ads/pinterest/accounts/{ad_account_id}` | Disconnect a Pinterest ad account. |
| `get_pinterest_ads_account` | `GET /api/uploadposts/ads/pinterest/account` | Get the Pinterest ad account. |
| `list_pinterest_campaigns` | `GET /api/uploadposts/ads/pinterest/campaigns` | List Pinterest campaigns. |
| `create_pinterest_campaigns` | `POST /api/uploadposts/ads/pinterest/campaigns` | Create Pinterest campaigns. |
| `update_pinterest_campaign` | `PATCH /api/uploadposts/ads/pinterest/campaigns/{campaign_id}` | Edit a Pinterest campaign. |
| `pause_pinterest_campaign` | `POST /api/uploadposts/ads/pinterest/campaigns/{campaign_id}/pause` | Pause a Pinterest campaign. |
| `resume_pinterest_campaign` | `POST /api/uploadposts/ads/pinterest/campaigns/{campaign_id}/resume` | Resume a Pinterest campaign. |
| `archive_pinterest_campaign` | `POST /api/uploadposts/ads/pinterest/campaigns/{campaign_id}/archive` | Archive a Pinterest campaign. |
| `list_pinterest_ad_groups` | `GET /api/uploadposts/ads/pinterest/ad-groups` | List Pinterest ad groups. |
| `create_pinterest_ad_groups` | `POST /api/uploadposts/ads/pinterest/ad-groups` | Create Pinterest ad groups. |
| `update_pinterest_ad_group` | `PATCH /api/uploadposts/ads/pinterest/ad-groups/{ad_group_id}` | Edit a Pinterest ad group. |
| `pause_pinterest_ad_group` | `POST /api/uploadposts/ads/pinterest/ad-groups/{ad_group_id}/pause` | Pause a Pinterest ad group. |
| `resume_pinterest_ad_group` | `POST /api/uploadposts/ads/pinterest/ad-groups/{ad_group_id}/resume` | Resume a Pinterest ad group. |
| `archive_pinterest_ad_group` | `POST /api/uploadposts/ads/pinterest/ad-groups/{ad_group_id}/archive` | Archive a Pinterest ad group. |
| `list_pinterest_ads` | `GET /api/uploadposts/ads/pinterest/ads` | List Pinterest ads. |
| `create_pinterest_ads` | `POST /api/uploadposts/ads/pinterest/ads` | Create Pinterest ads. |
| `update_pinterest_ad` | `PATCH /api/uploadposts/ads/pinterest/ads/{ad_id}` | Edit a Pinterest ad. |
| `pause_pinterest_ad` | `POST /api/uploadposts/ads/pinterest/ads/{ad_id}/pause` | Pause a Pinterest ad. |
| `resume_pinterest_ad` | `POST /api/uploadposts/ads/pinterest/ads/{ad_id}/resume` | Resume a Pinterest ad. |
| `archive_pinterest_ad` | `POST /api/uploadposts/ads/pinterest/ads/{ad_id}/archive` | Archive a Pinterest ad. |
| `get_pinterest_ads_insights` | `GET /api/uploadposts/ads/pinterest/insights` | Pinterest Ads metrics. |
| `list_pinterest_ads_pins` | `GET /api/uploadposts/ads/pinterest/pins` | List Pins to promote. |
| `describe_pinterest_ads_api` | `GET /api/uploadposts/ads/pinterest/api` | List the Pinterest Ads API operations. |
| `get_pinterest_ads_api` | `GET /api/uploadposts/ads/pinterest/api/{endpoint}` | Pinterest Ads API v5 GET (110 operations). |
| `post_pinterest_ads_api` | `POST /api/uploadposts/ads/pinterest/api/{endpoint}` | Pinterest Ads API v5 POST (59 operations). |
| `patch_pinterest_ads_api` | `PATCH /api/uploadposts/ads/pinterest/api/{endpoint}` | Pinterest Ads API v5 PATCH (36 operations). |
| `delete_pinterest_ads_api` | `DELETE /api/uploadposts/ads/pinterest/api/{endpoint}` | Pinterest Ads API v5 DELETE (18 operations). |

### X Ads

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `start_x_ads_connection` | `POST /api/uploadposts/ads/x/connect` | Connect an X ad account. |
| `list_x_ads_grant_accounts` | `GET /api/uploadposts/ads/x/grants/{grant_id}/accounts` | List the ad accounts of a sign-in. |
| `list_x_ads_accounts` | `GET /api/uploadposts/ads/x/accounts` | List connected ad accounts. |
| `connect_x_ads_account` | `POST /api/uploadposts/ads/x/accounts` | Connect one ad account of a sign-in. |
| `disconnect_x_ads_account` | `DELETE /api/uploadposts/ads/x/accounts/{account_id}` | Disconnect an ad account. |
| `get_x_ads_account` | `GET /api/uploadposts/ads/x/account` | Get the ad account. |
| `get_x_ads_account_access` | `GET /api/uploadposts/ads/x/account/access` | Get what the X user may do. |
| `list_x_ads_funding_instruments` | `GET /api/uploadposts/ads/x/funding-instruments` | List funding instruments. |
| `list_x_ads_promotable_users` | `GET /api/uploadposts/ads/x/promotable-users` | List promotable X users. |
| `list_x_ads_campaigns` | `GET /api/uploadposts/ads/x/campaigns` | List campaigns. |
| `create_x_ads_campaign` | `POST /api/uploadposts/ads/x/campaigns` | Create a campaign. |
| `get_x_ads_campaign` | `GET /api/uploadposts/ads/x/campaigns/{campaign_id}` | Get a campaign. |
| `update_x_ads_campaign` | `PATCH /api/uploadposts/ads/x/campaigns/{campaign_id}` | Update a campaign. |
| `delete_x_ads_campaign` | `DELETE /api/uploadposts/ads/x/campaigns/{campaign_id}` | Delete a campaign. |
| `pause_x_ads_campaign` | `POST /api/uploadposts/ads/x/campaigns/{campaign_id}/pause` | Pause a campaign. |
| `resume_x_ads_campaign` | `POST /api/uploadposts/ads/x/campaigns/{campaign_id}/resume` | Resume a campaign. |
| `list_x_ads_line_items` | `GET /api/uploadposts/ads/x/line-items` | List line items. |
| `create_x_ads_line_item` | `POST /api/uploadposts/ads/x/line-items` | Create a line item. |
| `get_x_ads_line_item` | `GET /api/uploadposts/ads/x/line-items/{line_item_id}` | Get a line item. |
| `update_x_ads_line_item` | `PATCH /api/uploadposts/ads/x/line-items/{line_item_id}` | Update a line item. |
| `delete_x_ads_line_item` | `DELETE /api/uploadposts/ads/x/line-items/{line_item_id}` | Delete a line item. |
| `pause_x_ads_line_item` | `POST /api/uploadposts/ads/x/line-items/{line_item_id}/pause` | Pause a line item. |
| `resume_x_ads_line_item` | `POST /api/uploadposts/ads/x/line-items/{line_item_id}/resume` | Resume a line item. |
| `list_x_ads_promoted_posts` | `GET /api/uploadposts/ads/x/promoted-posts` | List promoted posts. |
| `create_x_ads_promoted_posts` | `POST /api/uploadposts/ads/x/promoted-posts` | Promote posts in a line item. |
| `delete_x_ads_promoted_post` | `DELETE /api/uploadposts/ads/x/promoted-posts/{promoted_post_id}` | Stop promoting a post. |
| `list_x_ads_posts` | `GET /api/uploadposts/ads/x/posts` | List posts to promote. |
| `create_x_ads_post` | `POST /api/uploadposts/ads/x/posts` | Create a post to promote. |
| `boost_x_post` | `POST /api/uploadposts/ads/x/boost` | Boost an existing post. |
| `list_x_ads_targeting` | `GET /api/uploadposts/ads/x/targeting` | List targeting criteria. |
| `add_x_ads_targeting` | `POST /api/uploadposts/ads/x/targeting` | Add targeting criteria. |
| `delete_x_ads_targeting` | `DELETE /api/uploadposts/ads/x/targeting/{targeting_id}` | Remove a targeting criterion. |
| `list_x_ads_targeting_options` | `GET /api/uploadposts/ads/x/targeting/options/{kind}` | Search targeting values. |
| `get_x_ads_insights` | `GET /api/uploadposts/ads/x/insights` | Get ad metrics. |
| `list_x_ads_audiences` | `GET /api/uploadposts/ads/x/audiences` | List custom audiences. |
| `create_x_ads_audience` | `POST /api/uploadposts/ads/x/audiences` | Create a custom audience. |
| `get_x_ads_audience` | `GET /api/uploadposts/ads/x/audiences/{audience_id}` | Get a custom audience. |
| `delete_x_ads_audience` | `DELETE /api/uploadposts/ads/x/audiences/{audience_id}` | Delete a custom audience. |
| `update_x_ads_audience_users` | `POST /api/uploadposts/ads/x/audiences/{audience_id}/users` | Add or remove audience users. |
| `list_x_ads_lead_forms` | `GET /api/uploadposts/ads/x/lead-forms` | List lead forms. |
| `get_x_ads_lead_form` | `GET /api/uploadposts/ads/x/lead-forms/{lead_form_id}` | Get a lead form. |

### LinkedIn Ads

| Method | Endpoint | What it does |
| :-- | :-- | :-- |
| `start_linkedin_ads_connection` | `POST /api/uploadposts/ads/linkedin/connect` | Start connecting a LinkedIn ad account. |
| `list_linkedin_ads_grant_accounts` | `GET /api/uploadposts/ads/linkedin/grants/{grant_id}/accounts` | List the ad accounts a LinkedIn sign-in reaches. |
| `list_linkedin_ads_accounts` | `GET /api/uploadposts/ads/linkedin/accounts` | List connected LinkedIn ad accounts. |
| `connect_linkedin_ads_account` | `POST /api/uploadposts/ads/linkedin/accounts` | Connect one ad account of a LinkedIn sign-in. |
| `disconnect_linkedin_ads_account` | `DELETE /api/uploadposts/ads/linkedin/accounts/{account_id}` | Disconnect a LinkedIn ad account. |
| `get_linkedin_ads_account` | `GET /api/uploadposts/ads/linkedin/account` | Get the LinkedIn ad account. |
| `update_linkedin_ads_account` | `PATCH /api/uploadposts/ads/linkedin/account` | Update the LinkedIn ad account. |
| `list_linkedin_ads_account_users` | `GET /api/uploadposts/ads/linkedin/account/users` | List the members of the ad account and their roles. |
| `set_linkedin_ads_account_user` | `POST /api/uploadposts/ads/linkedin/account/users` | Give or change a member's role on the ad account. |
| `remove_linkedin_ads_account_user` | `DELETE /api/uploadposts/ads/linkedin/account/users/{member_id}` | Remove a member from the ad account. |
| `list_linkedin_ads_campaign_groups` | `GET /api/uploadposts/ads/linkedin/campaign-groups` | List campaign groups. |
| `create_linkedin_ads_campaign_group` | `POST /api/uploadposts/ads/linkedin/campaign-groups` | Create a campaign group. |
| `get_linkedin_ads_campaign_group` | `GET /api/uploadposts/ads/linkedin/campaign-groups/{object_id}` | Get a campaign group. |
| `update_linkedin_ads_campaign_group` | `PATCH /api/uploadposts/ads/linkedin/campaign-groups/{object_id}` | Update a campaign group. |
| `delete_linkedin_ads_campaign_group` | `DELETE /api/uploadposts/ads/linkedin/campaign-groups/{object_id}` | Delete a campaign group. |
| `pause_linkedin_ads_campaign_group` | `POST /api/uploadposts/ads/linkedin/campaign-groups/{object_id}/pause` | Pause a campaign group. |
| `resume_linkedin_ads_campaign_group` | `POST /api/uploadposts/ads/linkedin/campaign-groups/{object_id}/resume` | Resume a campaign group. |
| `archive_linkedin_ads_campaign_group` | `POST /api/uploadposts/ads/linkedin/campaign-groups/{object_id}/archive` | Archive a campaign group. |
| `get_linkedin_ads_campaign_group_insights` | `GET /api/uploadposts/ads/linkedin/campaign-groups/{object_id}/insights` | Report of a campaign group. |
| `list_linkedin_ads_campaigns` | `GET /api/uploadposts/ads/linkedin/campaigns` | List campaigns. |
| `create_linkedin_ads_campaign` | `POST /api/uploadposts/ads/linkedin/campaigns` | Create a campaign. |
| `get_linkedin_ads_campaign` | `GET /api/uploadposts/ads/linkedin/campaigns/{object_id}` | Get a campaign. |
| `update_linkedin_ads_campaign` | `PATCH /api/uploadposts/ads/linkedin/campaigns/{object_id}` | Update a campaign. |
| `delete_linkedin_ads_campaign` | `DELETE /api/uploadposts/ads/linkedin/campaigns/{object_id}` | Delete a campaign. |
| `pause_linkedin_ads_campaign` | `POST /api/uploadposts/ads/linkedin/campaigns/{object_id}/pause` | Pause a campaign. |
| `resume_linkedin_ads_campaign` | `POST /api/uploadposts/ads/linkedin/campaigns/{object_id}/resume` | Resume a campaign. |
| `archive_linkedin_ads_campaign` | `POST /api/uploadposts/ads/linkedin/campaigns/{object_id}/archive` | Archive a campaign. |
| `get_linkedin_ads_campaign_insights` | `GET /api/uploadposts/ads/linkedin/campaigns/{object_id}/insights` | Report of a campaign. |
| `list_linkedin_ads_creatives` | `GET /api/uploadposts/ads/linkedin/creatives` | List creatives (ads). |
| `create_linkedin_ads_creative` | `POST /api/uploadposts/ads/linkedin/creatives` | Create a creative (ad). |
| `get_linkedin_ads_creative` | `GET /api/uploadposts/ads/linkedin/creatives/{object_id}` | Get a creative (ad). |
| `update_linkedin_ads_creative` | `PATCH /api/uploadposts/ads/linkedin/creatives/{object_id}` | Update a creative (ad). |
| `delete_linkedin_ads_creative` | `DELETE /api/uploadposts/ads/linkedin/creatives/{object_id}` | Delete a creative (ad). |
| `pause_linkedin_ads_creative` | `POST /api/uploadposts/ads/linkedin/creatives/{object_id}/pause` | Pause a creative (ad). |
| `resume_linkedin_ads_creative` | `POST /api/uploadposts/ads/linkedin/creatives/{object_id}/resume` | Resume a creative (ad). |
| `archive_linkedin_ads_creative` | `POST /api/uploadposts/ads/linkedin/creatives/{object_id}/archive` | Archive a creative (ad). |
| `get_linkedin_ads_creative_insights` | `GET /api/uploadposts/ads/linkedin/creatives/{object_id}/insights` | Report of a creative (ad). |
| `boost_linkedin_ads_post` | `POST /api/uploadposts/ads/linkedin/boost` | Sponsor an existing Page post. |
| `get_linkedin_ads_insights` | `GET /api/uploadposts/ads/linkedin/insights` | Ads report. |
| `list_linkedin_ads_targeting_facets` | `GET /api/uploadposts/ads/linkedin/targeting/facets` | List targeting facets. |
| `search_linkedin_ads_targeting_entities` | `GET /api/uploadposts/ads/linkedin/targeting/entities` | Search targeting values. |
| `count_linkedin_ads_audience` | `POST /api/uploadposts/ads/linkedin/targeting/audience-count` | Forecast an audience size. |
| `get_linkedin_ads_budget_pricing` | `POST /api/uploadposts/ads/linkedin/budget-pricing` | Suggested bid and budget limits. |
| `list_linkedin_ads_pages` | `GET /api/uploadposts/ads/linkedin/pages` | List LinkedIn Pages of the signed-in member. |
| `list_linkedin_ads_page_posts` | `GET /api/uploadposts/ads/linkedin/pages/{organization_id}/posts` | List posts of a Page to sponsor. |
| `create_linkedin_ads_post` | `POST /api/uploadposts/ads/linkedin/posts` | Create an ads-only post. |
| `upload_linkedin_ads_image` | `POST /api/uploadposts/ads/linkedin/images` | Upload an image for ads. |
| `list_linkedin_ads_lead_forms` | `GET /api/uploadposts/ads/linkedin/lead-forms` | List lead gen forms. |
| `create_linkedin_ads_lead_form` | `POST /api/uploadposts/ads/linkedin/lead-forms` | Create a lead gen form. |
| `get_linkedin_ads_lead_form` | `GET /api/uploadposts/ads/linkedin/lead-forms/{form_id}` | Get a lead gen form. |
| `update_linkedin_ads_lead_form` | `PATCH /api/uploadposts/ads/linkedin/lead-forms/{form_id}` | Update a lead gen form. |
| `list_linkedin_ads_leads` | `GET /api/uploadposts/ads/linkedin/leads` | List leads. |
| `list_linkedin_ads_conversions` | `GET /api/uploadposts/ads/linkedin/conversions` | List conversion rules. |
| `create_linkedin_ads_conversion` | `POST /api/uploadposts/ads/linkedin/conversions` | Create a conversion rule. |
| `update_linkedin_ads_conversion` | `PATCH /api/uploadposts/ads/linkedin/conversions/{conversion_id}` | Update a conversion rule. |
| `associate_linkedin_ads_conversion` | `POST /api/uploadposts/ads/linkedin/conversions/{conversion_id}/campaigns` | Attach a conversion rule to campaigns. |
| `send_linkedin_ads_conversion_events` | `POST /api/uploadposts/ads/linkedin/conversions/events` | Send conversion events. |
<!-- /openapi:methods -->

## What a TikTok connection can do (`capabilities`)

Not every TikTok connection can do the same things. `client.list_users()`
(`GET /api/uploadposts/users`) returns a `capabilities` array on each profile's
TikTok account; check it before offering a feature.

| Capability | What it unlocks |
| --- | --- |
| `music` | `tiktok_music_id` and the volume/trim fields, plus `get_tiktok_trending_music()` and `search_tiktok_music()` |
| `location` | `tiktok_location_id` / `tiktok_location_name`, plus `get_tiktok_locations()` |
| `cover_image` | `tiktok_cover_image_url` |
| `cover_timestamp` | `cover_timestamp` |
| `draft` | `tiktok_upload_to_draft` or `post_mode="MEDIA_UPLOAD"` (same draft) |
| `video_privacy` | `privacy_level` on video |
| `photo_privacy` | `privacy_level` on photo posts |
| `profile_analytics` | `get_audience()` and `get_suggestions(type="hashtags")` with `platform="tiktok"` |
| `comments` | Comments on TikTok: `get_post_comments()` (top-level and replies), `create_comment()`, `delete_comment()`, `comment_action()` and `tiktok_first_comment` |
| `trend_search` | `get_suggestions(type="keywords")` with `platform="tiktok"` |

> **`comments` and `trend_search` need the account to be reconnected.** TikTok
> grants them at connect time, so an account linked before they existed keeps
> working for everything else but will not list them — reconnect it from Manage
> Users to enable them.

The Instagram account reports `capabilities` too: `audio` unlocks
`search_instagram_audio()` and `instagram_audio_id` / `instagram_audio_volume` /
`instagram_video_volume` on Reels; `caption_addons` the poll and comment prompt
fields and their results; `paid_partnership` `instagram_paid_partnership` /
`instagram_sponsor_ids`; `business_discovery`, `collab_invites` and
`copyright_check` the matching methods; `extra_metrics` the extra Instagram post
metrics. An account connected before the newer Instagram connection gets them by
reconnecting Instagram once (open the `connect_url` of
the `instagram_reconnect_required` error, or send a new connection link for the profile).

If a connection lacks a capability the upload field is simply ignored: the post
still publishes and the response carries a per-field `warnings` string. The
methods above answer with an error asking for a reconnection.

## TikTok music, location, cover and drafts

> Needs the `music`, `location`, `cover_image` or `draft` capability — see
> [What a TikTok connection can do](#what-a-tiktok-connection-can-do-capabilities).

```python
# 1. Pick a track and a place
tracks = client.get_tiktok_trending_music("my-profile", country_code="ES")["tracks"]
# ...or find one by name. TikTok has no music search endpoint, so this searches
# the trending charts Upload-Post caches, not TikTok's whole catalogue.
tracks = client.search_tiktok_music("my-profile", q="bossa", country_code="ES")["tracks"]
places = client.get_tiktok_locations("my-profile", "Madrid")["locations"]

# 2. Publish with them
client.upload_video(
    "video.mp4",
    title="Shot in Madrid",
    user="my-profile",
    platforms=["tiktok"],

    tiktok_music_id=tracks[0]["id"],
    tiktok_music_volume=70,             # 0-100, defaults to 50 when music is set
    tiktok_music_start=0,               # ms
    tiktok_music_end=15000,             # ms
    tiktok_original_sound_volume=30,    # 0-100, defaults to 50 so the original audio is not muted

    tiktok_location_id=places[0]["location_id"],
    tiktok_location_name=places[0]["location_name"],  # required together with the id

    tiktok_cover_image_url="https://example.com/cover.jpg",
    tiktok_is_ai_generated=False,
    tiktok_upload_to_draft=False,  # same draft as post_mode="MEDIA_UPLOAD"
)
```

### TikTok music, location, cover and draft options

| Option | Type | Capability | Notes |
| --- | --- | --- | --- |
| `tiktok_music_id` | str | `music` | Video + photos. The track `id` from `get_tiktok_trending_music()` or `search_tiktok_music()` (not `commercial_music_id`) |
| `tiktok_music_volume` | int | `music` | Video only. 0-100, defaults to 50 when music is set |
| `tiktok_music_start` | int | `music` | Video only. Music start offset in ms |
| `tiktok_music_end` | int | `music` | Video only. Music end offset in ms |
| `tiktok_original_sound_volume` | int | `music` | Video only. 0-100, defaults to 50 when music is set, so the original audio is not muted |
| `tiktok_location_id` | str | `location` | Video + photos. `location_id` from `get_tiktok_locations()` |
| `tiktok_location_name` | str | `location` | Required whenever `tiktok_location_id` is set |
| `tiktok_cover_image_url` | str | `cover_image` | Video only. Custom cover image URL |
| `tiktok_is_ai_generated` | bool | — | Video + photos. AI-generated content disclosure (aliases: `is_ai_generated`) |
| `tiktok_upload_to_draft` | bool | `draft` | Video + photos. Same draft as `post_mode="MEDIA_UPLOAD"` (aliases: `upload_to_draft`, `is_draft`). TikTok ignores the rest of the post settings |
| `tiktok_is_ads_only` | bool | — | Video. Only show in ads (alias: `is_ads_only`) |
| `tiktok_tto_invite_link` | str | — | Video. TikTok One invite link; needs branded content (alias: `tto_invite_link`) |
| `photo_cover_index` | int | — | Cover photo index for photo posts (0-based) |
| `privacy_level` | str | `photo_privacy` / `video_privacy` | Accepted on video and photo posts alike; which values the account may use is decided by TikTok, see the note below |
| `post_mode` | str | `draft` | `DIRECT_POST` or `MEDIA_UPLOAD`. `MEDIA_UPLOAD` is the same draft as `tiktok_upload_to_draft=True` |

## Platform-Specific Options

### TikTok (Video)
- `disable_duet` - Disable duet
- `disable_comment` - Disable comments
- `disable_stitch` - Disable stitch
- `cover_timestamp` - Timestamp in ms for cover
- `is_aigc` - AI-generated content flag
- `post_mode` - DIRECT_POST or MEDIA_UPLOAD. `MEDIA_UPLOAD` is the same draft as `tiktok_upload_to_draft=True`
- `brand_content_toggle` - Branded content toggle
- `brand_organic_toggle` - Brand organic toggle
- `tiktok_is_ads_only` - Only show the video in ads (alias: `is_ads_only`)
- `tiktok_tto_invite_link` - TikTok One invite link; needs branded content (alias: `tto_invite_link`)

> **TikTok particularity:** `privacy_level` works on video and photo posts
> alike, but **TikTok decides per account which values are available**. A
> private account, for example, is offered `FOLLOWER_OF_CREATOR`,
> `MUTUAL_FOLLOW_FRIENDS` and `SELF_ONLY`, with no `PUBLIC_TO_EVERYONE`; asking
> for one the account does not have fails with
> `error_code="tiktok_privacy_unavailable"` and an error listing the ones it
> does have. Omit it on video and TikTok applies the account's own default; on
> photo posts it defaults to `PUBLIC_TO_EVERYONE`. To offer only the values that
> will actually work, ask the account with
> `client.get_tiktok_publishing_settings(profile)` and read
> `privacy_level_options`.

See [TikTok music, location, cover and drafts](#tiktok-music-location-cover-and-drafts)
for the music, location, cover and draft options.

### TikTok (Photos)
- `privacy_level` - PUBLIC_TO_EVERYONE, MUTUAL_FOLLOW_FRIENDS, FOLLOWER_OF_CREATOR, SELF_ONLY
- `post_mode` - DIRECT_POST or MEDIA_UPLOAD. `MEDIA_UPLOAD` is the same draft as `tiktok_upload_to_draft=True`
- `auto_add_music` - Auto add music
- `photo_cover_index` - Index of photo for cover (0-based)
- `disable_comment` - Disable comments
- `tiktok_music_id` - Commercial Music Library track id
- `tiktok_location_id` / `tiktok_location_name` - Location tag, both required together
- `tiktok_is_ai_generated` - AI-generated content disclosure
- `tiktok_upload_to_draft` - Same draft as `post_mode="MEDIA_UPLOAD"` (aliases: `upload_to_draft`, `is_draft`)

> TikTok's photo contract takes the music track id alone: `tiktok_music_volume`,
> `tiktok_music_start`, `tiktok_music_end`, `tiktok_original_sound_volume` and
> `tiktok_cover_image_url` are video-only. `post_mode="MEDIA_UPLOAD"` and
> `tiktok_upload_to_draft=True` are aliases of the same draft.

### Instagram
- `media_type` - REELS, STORIES, IMAGE
- `share_to_feed` - Share to feed (for Reels/Stories)
- `collaborators` - Comma-separated collaborator usernames
- `cover_url` - Custom cover URL
- `audio_name` - Audio track name
- `user_tags` - Comma-separated user tags
- `location_id` - Location ID
- `thumb_offset` - Thumbnail offset
- `instagram_alt_text` - Alt text (string, or JSON list / one per carousel item)

### YouTube
- `tags` - List or comma-separated tags
- `categoryId` - Category ID (default: "22" People & Blogs)
- `privacyStatus` - public, unlisted, private
- `embeddable` - Allow embedding
- `license` - youtube, creativeCommon
- `publicStatsViewable` - Show public stats
- `thumbnail_url` - Custom thumbnail URL
- `selfDeclaredMadeForKids` - Made for kids (COPPA)
- `containsSyntheticMedia` - AI/synthetic content flag
- `defaultLanguage` - Title/description language (BCP-47)
- `defaultAudioLanguage` - Audio language (BCP-47)
- `allowedCountries` / `blockedCountries` - Country restrictions
- `hasPaidProductPlacement` - Paid placement flag
- `recordingDate` - Recording date (ISO 8601)
- `youtube_playlist_id` - Playlist ID (single string, list, or comma-separated) to add the uploaded video to after publishing
- `youtube_notify_subscribers` - Notify subscribers (default `true`; send `false` to skip)
- `youtube_publish_at` - RFC3339 time; uploads as private and schedules on YouTube
- `youtube_localizations` - Translated title/description per language: `{"es": {"title": ..., "description": ...}}`
- `youtube_brand_partner` - Brand partner channel id (`UC…`) for creator-initiated brand partner access

### LinkedIn
- `visibility` / `linkedin_visibility` - PUBLIC, CONNECTIONS, LOGGED_IN, CONTAINER
- `target_linkedin_page_id` - Page ID for organization posts
- `linkedin_alt_text` - Alt text per image (string, JSON list, or repeated)
- `linkedin_disable_reshare` - Disable reshare by others
- `linkedin_link_title` / `linkedin_link_description` / `linkedin_thumbnail_alt_text` - Article/link-share overrides
- `linkedin_target_geo_locations` / `linkedin_target_industries` / `linkedin_target_seniorities` / `linkedin_target_job_functions` / `linkedin_target_staff_count_ranges` / `linkedin_target_interface_locales` / `linkedin_target_degrees` / `linkedin_target_fields_of_study` / `linkedin_target_organizations` - Page targeting (needs `target_linkedin_page_id`)
- `linkedin_target_entities` - Raw targeting JSON instead of the fields above
- `linkedin_target_check_audience` - Reject if LinkedIn reports fewer than 300 followers in the segment
- `linkedin_subtitles` / `linkedin_subtitles_url` / `linkedin_subtitles_text` - English SRT captions on video

### Facebook
- `facebook_page_id` - Facebook Page ID (required)
- `video_state` - PUBLISHED, DRAFT
- `facebook_media_type` - REELS, STORIES, or VIDEO (normal page video)
- `facebook_long_reel` - Reel longer than 90 s: `video` (default: published whole as a Page video, `facebook_media_type` becomes VIDEO, with a warning; `facebook_collaborators` and `facebook_is_ai_generated` are then ignored) or `trim` (cut to 90 s, stays a Reel)
- `thumbnail_url` - Thumbnail URL for normal page videos (only when `facebook_media_type` is VIDEO)
- `facebook_link_url` - URL for text posts
- `facebook_alt_text` - Alt text per photo (string, `facebook_alt_text[]`, or JSON array)
- `facebook_place_id` - Place id on feed/photos/videos/reels
- `facebook_targeting` / `facebook_feed_targeting` - JSON audience objects
- `facebook_call_to_action` / `facebook_child_attachments` / `facebook_multi_share_end_card` - Link post CTA and carousel
- `facebook_is_ai_generated` - AI-generated flag on Reels
- `facebook_collaborators` - Page ids to invite on Reels
- `facebook_unpublished_content_type` - DRAFT / INLINE_CREATED / ADS_POST on page video (`SCHEDULED` is rejected; use `scheduled_date`)
- `facebook_no_story` / `facebook_secret` - Page video flags

### Pinterest
- `pinterest_board_id` - Board ID
- `pinterest_link` - Destination link
- `pinterest_alt_text` - Alt text for photos
- `pinterest_cover_image_url` - Cover image URL (video)
- `pinterest_cover_image_key_frame_time` - Key frame time in seconds (values larger than the video duration are treated as milliseconds)
- `pinterest_board_section_id` - Board section id
- `pinterest_ai_disclosures` - `AI_MODIFIED` and/or `SYNTHETIC_PERFORMER`
- `pinterest_carousel_titles` / `pinterest_carousel_descriptions` / `pinterest_carousel_links` - Per-slide carousel fields (2–5 photos)
- `pinterest_carousel_index` - 0-based cover slide

### X (Twitter)
- `reply_settings` - everyone, following, mentionedUsers, subscribers, verified
- `nullcast` - Promoted-only post
- `tagged_user_ids` - User IDs to tag
- `place_id` / `geo_place_id` - Location place ID
- `quote_tweet_id` - Tweet ID to quote
- `poll_options` - Poll options (2-4)
- `poll_duration` - Poll duration in minutes (5-10080)
- `for_super_followers_only` - Exclusive for super followers
- `community_id` - Community ID
- `share_with_followers` - Share community post with followers
- `card_uri` - Card URI for Twitter Cards
- `x_long_text_as_post` - Post long text as single post
- `x_thread_image_layout` - Comma-separated image layout for thread (e.g. "4,4" or "2,3,1"). Each value 1-4, total must equal image count. Auto-chunks into groups of 4 when >4 images.
- `x_alt_text` - Alt text (string, `x_alt_text[]`, or JSON array; ≤1000 chars)
- `x_subtitles` / `x_subtitles_url` / `x_subtitles_language` / `x_subtitles_name` - Video SRT captions
- `x_paid_partnership` - Paid partnership flag on the first post
- `x_article_title` / `x_article_body` / `x_article_content_state` / `x_article_draft` / `x_article_cover_media` - X Articles (text; Premium). Articles have two heading levels: a `### Heading` in the body, or a `header-three` block in `x_article_content_state`, is published as `header-two`

### Threads
- `threads_long_text_as_post` - Post long text as single post (vs thread). Over 500 UTF-8 bytes this sends an official long post instead of truncating.
- `threads_thread_media_layout` - Comma-separated list of how many media items to include in each Threads post (e.g. "5,5" or "3,4,3"). Each value 0-20, total must equal media count. Auto-chunks into groups of 20 when >20 items.
- `threads_topic_tag` - Topic tag for the Threads post (1-50 characters, no periods or ampersands). One tag per post. Helps increase reach.
- `threads_reply_control` - Who can reply: `everyone`, `accounts_you_follow`, `mentioned_only`, `parent_post_author_only`, `followers_only`
- `threads_alt_text` - Alt text per image/video (`threads_alt_text[]`)
- `threads_reply_to_id` / `threads_quote_post_id` - Reply or quote
- `threads_link_attachment` - Force link preview (text)
- `threads_poll_options` - 2–4 poll options (text)
- `threads_auto_publish_text` - Skip the second publish call on text posts
- `threads_gif_id` / `threads_spoiler_media` / `threads_text_spoilers` / `threads_ghost_post` - GIF, spoilers and ghost posts
- `threads_location_id` - Tag a place (id from `search_threads_locations()`)
- `threads_share_to_instagram` / `threads_share_to_instagram_dark_mode` - Also share to the Instagram Story
- `threads_enable_reply_approvals` - Replies wait for approval (`list_threads_pending_replies()`, `comment_action()` with `approve` / `ignore`)
- `threads_allowlisted_country_codes` - Show the post only in these countries (eligible accounts: `get_threads_geo_gating_eligibility()`)

### Reddit
Reddit uploads currently return `error_code=reddit_unavailable` until the Reddit app is restored.

- `subreddit` - Subreddit name (without r/)
- `flair_id` - Flair template ID
- `reddit_nsfw` / `reddit_spoiler` / `reddit_resubmit` / `reddit_send_replies` - Booleans
- `reddit_flair_text` - Custom text for editable flairs
- `reddit_gallery_captions` / `reddit_gallery_urls` - Per-image gallery caption and outbound URL

### Google Business
- `gbp_location_id` - Location, e.g. `"accounts/123/locations/456"` (list them with `get_google_business_locations`). Required when the account has more than one location; the API only auto-selects when exactly one exists.
- `gbp_post_type` - `MEDIA`, `PHOTO` or `GALLERY` to publish into the location's photo gallery instead of creating a Local Post. Any other value, or omitting it, keeps the Local Post behaviour.
- `gbp_media_category` - Gallery category, default `ADDITIONAL`. One of `COVER`, `PROFILE`, `LOGO`, `EXTERIOR`, `INTERIOR`, `PRODUCT`, `AT_WORK`, `FOOD_AND_DRINK`, `MENU`, `COMMON_AREA`, `ROOMS`, `TEAMS`, `ADDITIONAL`.
- `gbp_topic_type` - STANDARD, EVENT or OFFER
- `gbp_media_url` / `gbp_media_format` - Media attached to the post
- `gbp_cta_type` / `gbp_cta_url` - Call-to-action button
- `gbp_event_title` / `gbp_event_start_date` / `gbp_event_start_time` / `gbp_event_end_date` / `gbp_event_end_time` - Used with `gbp_topic_type="EVENT"`
- `gbp_offer_coupon` / `gbp_offer_redeem_url` / `gbp_offer_terms` - Used with `gbp_topic_type="OFFER"`
- `gbp_coupon_code` / `gbp_redeem_url` / `gbp_terms` - Aliases of the offer fields above (legacy names still win if both are sent)
- `gbp_language_code` - BCP-47 language (default `en`)
- `gbp_recurrence` (`DAILY`, `WEEKLY`, `MONTHLY`) with `gbp_recurrence_days` / `gbp_recurrence_day_of_month` / `gbp_recurrence_week_occurrence` / `gbp_recurrence_end` - Recurring EVENT and OFFER posts
- `gbp_scheduled_time` - Google's own scheduling (RFC 3339 with time zone)
- `gbp_multi_media` - With a list in `gbp_media_url` (sent as `gbp_media_url[]`): several photos, max 10
- `gbp_alert_type` - For ALERT posts (`COVID_19`)
- `gbp_upload_to_gallery` - Same as `gbp_post_type="MEDIA"`

List, read, edit and delete the posts afterwards with `list_google_business_posts`,
`get_google_business_post`, `edit_post` and `unpublish_post`, or pin the location a
profile publishes to with `pin_google_business_location`.

```python
locations = client.get_google_business_locations("my-profile")

# Publish a photo straight into the location's gallery
client.upload_photos(
    ["storefront.jpg"],
    user="my-profile",
    platforms=["google_business"],
    gbp_location_id=locations["locations"][0]["name"],
    gbp_post_type="GALLERY",
    gbp_media_category="EXTERIOR",
)
```

### Bluesky
- `bluesky_link_url` - External embed link preview (text)
- `bluesky_alt_text` - Alt text per image/video (JSON array, `||`-separated, or string)
- `bluesky_langs` - Comma list, max 3 BCP-47 codes
- `bluesky_labels` - `porn`, `sexual`, `nudity`, `graphic-media`
- `bluesky_gallery` - Publish up to 10 images as a gallery (`false` keeps the first 4). With more than 10, the first 10 are published and the response carries a `warnings` entry
- `bluesky_threadgate` / `bluesky_reply_settings` - Who can reply
- `bluesky_postgate` / `bluesky_quote_settings` - `disable_quotes` to block quotes
- `bluesky_quote_uri` / `bluesky_quote_id` / `bluesky_quote_url` - Quote another post
- `bluesky_tags` - Up to 8 extra hashtags stored on the post, not shown in the text
- `bluesky_created_at` - Date Bluesky shows the post with (ISO 8601 with timezone, not in the future)
- `bluesky_thread_overflow` - Text over 300 characters goes on as replies instead of being cut
- `bluesky_gif_as_video` - A single animated GIF published as a looping video
- `bluesky_captions` - Video subtitles: `[{"lang": "es", "url": "https://.../es.vtt"}]` (WebVTT)
- `bluesky_video_presentation` - `default` or `gif`

### Discord
- `discord_thread_id` / `discord_thread_name` / `discord_applied_tags` - Thread or forum post
- `discord_embeds` / `discord_poll` / `discord_allowed_mentions` - JSON
- `discord_username` / `discord_avatar_url` - Per-post webhook identity
- `discord_alt_text` / `discord_flags` / `discord_tts` / `discord_max_file_mb`

### Telegram
- `telegram_parse_mode` - `MarkdownV2` or `HTML`
- `telegram_message_thread_id` - Forum topic
- `telegram_disable_notification` / `telegram_protect_content` / `telegram_has_spoiler` / `telegram_pin`
- `telegram_link_preview` / `telegram_reply_markup` / `telegram_as_document`
- `telegram_caption_overflow` - `truncate` (default) or `split`
- `telegram_media_urls` - Comma-separated public URLs for a mixed album
- `telegram_title` / `telegram_first_comment` - Telegram text and first comment
- `telegram_poll` / `telegram_location` / `telegram_venue` / `telegram_contact` / `telegram_dice` / `telegram_game_short_name` - Send a poll, a (live) location, a venue, a contact or a dice instead of a plain message (Telegram's JSON shapes)
- `telegram_pin_notify` - Notify the members when pinning
- `telegram_reply_to_message_id` / `telegram_reply_quote` / `telegram_reply_parameters` - Reply to a message
- `telegram_link_preview_options` / `telegram_entities` / `telegram_caption_entities` / `telegram_show_caption_above_media` - Formatting
- `telegram_first_comment_as_reply` - The first comment as a reply to the post (default `True`)
- `telegram_direct_messages_topic_id` / `telegram_suggested_post_parameters` / `telegram_ephemeral_message_parameters` / `telegram_message_effect_id`
- `telegram_send_as` (`animation`, `video_note`, `live_photo`, `document`, `audio`, `voice`...) with `telegram_performer` / `telegram_title_audio` / `telegram_duration` / `telegram_length` / `telegram_emoji` / `telegram_live_photo_photo`
- `telegram_paid_star_count` / `telegram_paid_payload` - Paid media unlocked with Telegram Stars
- `telegram_cover` / `telegram_thumbnail` (local file or URL) / `telegram_start_timestamp` / `telegram_send_by_url` / `telegram_disable_content_type_detection`

### Mastodon
- `mastodon_visibility` / `mastodon_sensitive` / `mastodon_spoiler_text` / `mastodon_language`
- `mastodon_alt_text` - `|`-separated for albums
- `mastodon_poll_options` / `mastodon_poll_expires_in` / `mastodon_poll_multiple`
- `mastodon_scheduled_at` - ISO 8601, at least 5 minutes ahead

### WordPress
- `wordpress_status` / `wordpress_date` - `publish`, `draft`, `pending`, `future` (`date` required for `future`)
- `wordpress_categories` / `wordpress_tags` / `wordpress_excerpt` / `wordpress_slug`
- `wordpress_alt_text` / `wordpress_media_caption` / `wordpress_block_format`

### Lemmy
- `lemmy_url` / `lemmy_community` / `lemmy_nsfw` / `lemmy_language_id` / `lemmy_alt_text`

### Slack
- `slack_markdown` / `slack_mrkdwn` / `slack_blocks` / `slack_alt_text`
- `slack_first_comment_mode` - `separate` (default) or `inline`

### Nostr
- `nostr_kind` - `1` default, `20` picture, `22` short video, `34235` video, `30023` long-form
- `nostr_long_form` - Shorthand for kind 30023

### Dev.to
- `devto_tags` / `devto_canonical_url` / `devto_description` / `devto_main_image` / `devto_series` / `devto_published`

### Hashnode
- `hashnode_body` / `content` - Article body
- `hashnode_tags` / `hashnode_original_article_url` / `hashnode_subtitle` / `hashnode_cover_image_url` / `hashnode_draft`

### Whop
- `whop_body` / `whop_pinned` / `whop_is_mention` / `whop_paywall_amount` / `whop_paywall_currency` / `whop_attachment_ids`

### Listmonk
- `listmonk_content_type` - `richtext` (default), `markdown`, `html`, `plain`
- `listmonk_send_at` / `listmonk_lists` / `listmonk_template_id` / `listmonk_media_ids`

## Common Options

These options work across all upload methods:

| Option | Description |
|--------|-------------|
| `title` | Post title/caption (required) |
| `user` | Profile name (required) |
| `platforms` | Target platforms list (required) |
| `first_comment` | First comment to post |
| `tiktok_first_comment` | First comment for TikTok only (needs the `comments` capability) |
| `alt_text` | Alt text for accessibility |
| `scheduled_date` | ISO date for scheduling |
| `timezone` | Timezone for scheduled date |
| `add_to_queue` | Add to posting queue |
| `max_posts_per_slot` | Max posts per queue slot (overrides profile setting) |
| `async_upload` | Process asynchronously (default: True) |
| `paid_partnership` | Sponsored post. Mapped to each network's native label (TikTok `brand_content_toggle`, YouTube `hasPaidProductPlacement`, X `paid_partnership`); Facebook and Pinterest also need `facebook_sponsor_id` / `pinterest_sponsor_id`. Networks without a label publish without it, with a warning. A network-specific field wins. TikTok's own switch: `disclose_commercial` with `your_brand` / `branded_content` |

## Error Handling

```python
from upload_post import UploadPostClient, UploadPostError

client = UploadPostClient("YOUR_API_KEY")

try:
    response = client.upload_video("video.mp4", **options)
    print("Upload successful:", response)
except UploadPostError as e:
    print("Upload failed:", str(e))
    print(e.status_code)   # HTTP status, or None if no answer arrived
    print(e.error_code)    # stable code, e.g. "bluesky_dm_scope_missing", "TEAM_SEAT_SUSPENDED"
    print(e.response)      # decoded JSON body of the error
    print(e.retry_after)   # Retry-After seconds, when the API sent it
    print(e.error_type)    # `error_type` of the body, where the API sends one
```

Error bodies differ by area of the API (`error_code`, `reason`, `code` or
`error_type`); `error_code` reads the first of `error_code`, `code` and
`reason`. Methods marked *not generally available* answer HTTP 503 (for example
`webhook_subscriptions_disabled` or `post_approvals_disabled`) until the feature
is switched on for your account.

## Development: methods generated from the OpenAPI spec

`codegen/openapi.json` is a copy of the API's OpenAPI spec. Every operation in it
either has a hand-written method (listed in `codegen/sdk-map.json` under
`existing`), is left out on purpose (`excluded`, with the reason), or gets a
generated method from `codegen/generate.py` (standard library only; the same
file lives in the npm SDK). The client offers only what is switched on in
production: operations that are off there go in `excluded`, the ones production
switched on although the spec still marks them go in `available`, and
`hidden_fields` / `descriptions` keep fields and texts of features that are off
out of the generated methods (`tests/test_production_switches.py` checks it):

```bash
cp <spec> codegen/openapi.json        # the API's openapi/openapi.json
python3 codegen/generate.py           # rewrites the generated part of api_client.py and this README
python3 codegen/generate.py --check   # fails if they are out of date
python -m pytest tests
```

`tests/test_openapi_coverage.py` fails when an operation of the spec has no
method, and calls every method to check it sends the HTTP method and path of its
operation. `tests/test_upload_fields.py` fails when an upload drops a form field
the spec gives that endpoint. Generated code sits between `<openapi:...>`
markers: do not edit it by hand.

## Links

- [Upload-Post Website](https://www.upload-post.com)
- [API Documentation](https://docs.upload-post.com)
- [Dashboard](https://app.upload-post.com)

## License

MIT

<!-- deployed 2026-03-16 17:49 UTC -->
