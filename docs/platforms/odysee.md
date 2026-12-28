# Odysee API: 14 endpoints with pricing and code examples

Call 14 Odysee endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`odysee/category-videos`](../models/odysee/category-videos.md) | List featured videos from Odysee channels organized by category and language. | from $0.018 per run, depending on parameters |
| [`odysee/channel-search`](../models/odysee/channel-search.md) | Search Odysee channels matching a keyword to retrieve channel profiles, follower counts, and descriptions. Each query returns up to 20… | from $0.018 per run, depending on parameters |
| [`odysee/comments`](../models/odysee/comments.md) | List comments and thread replies for an Odysee video using its unique video identifier. | from $0.045 per run, depending on parameters |
| [`odysee/livestreams`](../models/odysee/livestreams.md) | List active live streams on Odysee sorted by current viewer count in descending order. Takes an optional page token to navigate additional… | from $0.018 per run, depending on parameters |
| [`odysee/playlists`](../models/odysee/playlists.md) | List video playlists on Odysee filtered by channel username or topic tag, with support for trending, newest, and support-based sort orders. | from $0.011749 per run, depending on parameters |
| [`odysee/related-videos`](../models/odysee/related-videos.md) | Get a list of up to 30 videos related to a target video using its ID and title. Results include video metadata, channel information, and… | from $0.027 per run, depending on parameters |
| [`odysee/search`](../models/odysee/search.md) | Search for videos on Odysee by keyword and retrieve metadata including channel details, durations, and view counts. | from $0.002084 to $0.006252 per run, depending on parameters |
| [`odysee/superchats`](../models/odysee/superchats.md) | List tip-backed comments and hyperchats for an Odysee video using its video identifier. Returns comment text, author channel details,… | from $0.018 per run, depending on parameters |
| [`odysee/tag`](../models/odysee/tag.md) | List content posts matching a specified tag from Odysee. Accepts a tag name with optional sort and pagination parameters. | from $0.002084 to $0.02084 per run, depending on parameters |
| [`odysee/trending`](../models/odysee/trending.md) | List currently trending videos on Odysee along with titles, channel information, durations, and tags. | from $0.002084 to $0.006252 per run, depending on parameters |
| [`odysee/user-live`](../models/odysee/user-live.md) | Check whether an Odysee channel is currently broadcasting live using its handle, URL, or channel ID. Returns playback links, start times,… | from $0.001 per run, depending on parameters |
| [`odysee/user-posts`](../models/odysee/user-posts.md) | List content posts from a specified Odysee channel identifier. Returns item details such as video titles, view metrics, duration, tags,… | from $0.048 to $0.48 per run, depending on parameters |
| [`odysee/video`](../models/odysee/video.md) | Look up metadata and channel information for a single Odysee video using its web link or LBRY address. | from $0.001 per run, depending on parameters |
| [`odysee/video-stream`](../models/odysee/video-stream.md) | Get the direct media stream URL for an Odysee video using its web link or LBRY URI. | from $0.001 per run, depending on parameters |

## Quick start

[Preview `odysee/category-videos` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=odysee%2Fcategory-videos) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/category-videos", "category": "technology"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
