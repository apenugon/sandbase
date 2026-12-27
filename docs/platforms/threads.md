# Threads API: 15 endpoints with pricing and code examples

Call 15 Threads endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 4 endpoints with a shared daily allowance](../browse/free-quota.md#quota-threads) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price |
|---|---|---|
| [`threads/web/post-detail`](../models/threads/web/post-detail.md) | Returns detailed information for a specific Threads post using its numeric ID. Call this endpoint to inspect post content and metadata… | $0.002 per call |
| [`threads/web/post-detail-v2`](../models/threads/web/post-detail-v2.md) | Returns detailed information for a specific Threads post. Queries can be performed using either a full post link or a post short code as… | $0.002 per call |
| [`threads/web/post-detail-v3`](../models/threads/web/post-detail-v3.md) | Get core text content and engagement metrics for a Threads post using its full URL. Returns flat fields including like, reply, repost, and… | $0.002 per call |
| [`threads/web/post-detail-v4`](../models/threads/web/post-detail-v4.md) | Get comprehensive data for a public Threads post by providing its numeric ID, short code, or web URL. The response includes post content,… | $0.002 per call |
| [`threads/web/search-posts-v2`](../models/threads/web/search-posts-v2.md) | Search top posts on Threads by keyword, exact phrase, and custom timestamp ranges. | $0.004 per call |
| [`threads/web/search-profiles`](../models/threads/web/search-profiles.md) | Searches Threads user profiles based on a specified text query string. Returns matching user accounts and profile information from the… | $0.003 per call |
| [`threads/web/search-profiles-v2`](../models/threads/web/search-profiles-v2.md) | Search Threads profiles by keyword. Returns matching user accounts with their profile identifiers, display names, verification status, and… | $0.004 per call |
| [`threads/web/search-recent`](../models/threads/web/search-recent.md) | Searches recent public Threads posts matching a specified keyword or hashtag. | $0.002 per call (free daily quota) |
| [`threads/web/search-recent-v2`](../models/threads/web/search-recent-v2.md) | Search recent Threads posts grouped into thread structures using keywords or exact phrases. Returns thread items, post text, author… | $0.004 per call |
| [`threads/web/search-top-v2`](../models/threads/web/search-top-v2.md) | Search top Threads posts grouped by conversation thread using keywords and time filters. | $0.004 per call |
| [`threads/web/user-info`](../models/threads/web/user-info.md) | Get a Threads (Meta) user profile by username: name, bio, follower count and verification status. | $0.002 per call (free daily quota) |
| [`threads/web/user-info-by-id`](../models/threads/web/user-info-by-id.md) | Returns detailed Threads user profile information based on a specified user ID. Ideal for retrieving public account metadata directly… | $0.002 per call (free daily quota) |
| [`threads/web/user-posts`](../models/threads/web/user-posts.md) | Returns a list of posts from a specified Threads account. Accepts a user identifier and an optional pagination cursor to retrieve… | $0.002 per call (free daily quota) |
| [`threads/web/user-replies`](../models/threads/web/user-replies.md) | Returns a list of replies posted by a specific Threads user. Query replies using a target user identifier and an optional pagination cursor. | $0.002 per call |
| [`threads/web/user-reposts`](../models/threads/web/user-reposts.md) | Returns a list of reposted threads for a specified Threads user account. Requires the user ID and supports pagination via an optional… | $0.002 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/post-detail", "post_id": "3349029093483693129"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
