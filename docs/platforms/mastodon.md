# Mastodon API: 22 endpoints with pricing and code examples

Call 22 Mastodon endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Mastodon in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Mastodon%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price |
|---|---|---|
| [`mastodon/custom-emojis`](../models/mastodon/custom-emojis.md) | List custom emojis available on a specified Mastodon server along with their categories, image links, and shortcodes. Results can be… | from $0.0045 per run, depending on parameters |
| [`mastodon/featured-tags`](../models/mastodon/featured-tags.md) | List the featured hashtags pinned to a Mastodon user profile along with post counts for each tag. Provide a username, handle, or profile… | from $0.045 per run, depending on parameters |
| [`mastodon/fediverse-stats`](../models/mastodon/fediverse-stats.md) | Retrieve network-wide metrics for Mastodon, including server counts, total accounts, and active users over time or broken down by category… | from $0.045 per run, depending on parameters |
| [`mastodon/followers`](../models/mastodon/followers.md) | List accounts following a designated Mastodon profile along with their account metadata and metrics. Supply an account username, handle,… | from $0.005 per run, depending on parameters |
| [`mastodon/following`](../models/mastodon/following.md) | List the accounts that a target Mastodon user follows, along with their profile details and engagement metrics. Accepts an account… | from $0.005 per run, depending on parameters |
| [`mastodon/hashtag`](../models/mastodon/hashtag.md) | Get public posts tagged with a specific hashtag from a target Mastodon instance. Provide a hashtag without the hash symbol to return… | from $0.002084 to $0.01042 per run, depending on parameters |
| [`mastodon/hashtag-detail`](../models/mastodon/hashtag-detail.md) | Look up seven-day post volumes and distinct account totals for a specified hashtag on a Mastodon server. Returns overall activity along… | from $0.001 per run, depending on parameters |
| [`mastodon/instance-activity`](../models/mastodon/instance-activity.md) | Get weekly usage metrics for a specified Mastodon server, including counts for logins, posts, and new user registrations. | from $0.045 per run, depending on parameters |
| [`mastodon/likers`](../models/mastodon/likers.md) | List accounts that favourited a specific Mastodon post using its numeric ID or public web link. | from $0.005 per run, depending on parameters |
| [`mastodon/poll-detail`](../models/mastodon/poll-detail.md) | Get voting tallies, option breakdowns, voter counts, and expiration data for a specific Mastodon poll using its poll ID. | from $0.001 per run, depending on parameters |
| [`mastodon/post-detail`](../models/mastodon/post-detail.md) | Get engagement metrics, text content, author data, and mentions for a specific Mastodon post using its ID or URL. | from $0.001 per run, depending on parameters |
| [`mastodon/post-edits`](../models/mastodon/post-edits.md) | Get the complete revision history for a Mastodon post, ordered from oldest to newest version. Accepts a numeric post ID or a direct post… | from $0.005021 per run, depending on parameters |
| [`mastodon/post-thread`](../models/mastodon/post-thread.md) | Fetch a specific Mastodon post along with its entire conversation context, including parent posts and reply threads. Provide a post ID… | from $0.001 per run, depending on parameters |
| [`mastodon/posts-batch`](../models/mastodon/posts-batch.md) | Retrieve full post details, engagement statistics, and author information for up to 20 Mastodon post IDs from a specific server instance. | from $0.005021 per run, depending on parameters |
| [`mastodon/profile`](../models/mastodon/profile.md) | Get profile metadata, statistics, and bio details for a specific Mastodon user handle and instance. | from $0.002084 per run, depending on parameters |
| [`mastodon/profiles-batch`](../models/mastodon/profiles-batch.md) | Look up full profile details for up to 20 accounts on a given Mastodon server using their account IDs. | from $0.005021 per run, depending on parameters |
| [`mastodon/reposters`](../models/mastodon/reposters.md) | List Mastodon accounts that boosted or reblogged a specific post using its ID or direct link. | from $0.005 per run, depending on parameters |
| [`mastodon/search`](../models/mastodon/search.md) | Search for Mastodon accounts or hashtags matching a specific keyword on a chosen server instance. | from $0.005021 per run, depending on parameters |
| [`mastodon/servers`](../models/mastodon/servers.md) | List Mastodon instances listed in the project directory filtered by category, language, or search terms. | from $0.012605 per run, depending on parameters |
| [`mastodon/timeline`](../models/mastodon/timeline.md) | List recent public posts from a specified Mastodon instance timeline. Accepts an instance domain, a result limit, and pagination tokens. | from $0.002084 to $0.01042 per run, depending on parameters |
| [`mastodon/trending`](../models/mastodon/trending.md) | List currently trending posts from a chosen Mastodon instance. Accepts an optional instance domain, result limit, and pagination token. | from $0.002084 to $0.01042 per run, depending on parameters |
| [`mastodon/user-posts`](../models/mastodon/user-posts.md) | Retrieve public status changes from a specified Mastodon account. Provide an account handle and an optional instance domain to fetch… | from $0.002084 to $0.01042 per run, depending on parameters |

## Quick start

[Preview `mastodon/custom-emojis` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mastodon%2Fcustom-emojis) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/custom-emojis"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
