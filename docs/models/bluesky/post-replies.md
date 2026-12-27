# Bluesky Post Replies API: pricing, parameters and code examples

`bluesky/post-replies` · data API · Bluesky · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bluesky.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bluesky%2Fpost-replies#inspect)

**Price:** about $0.00085 per call · **Modes:** sync

List direct replies to a Bluesky post using its URL or AT URI. Returns reply text, author details, and engagement metrics.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00085**

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bluesky/post-replies", "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bluesky/post-replies', {'url': 'https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bluesky/post-replies", {
  "url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bluesky/post-replies", sandbase.Params{
	"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l",
})
```

Same call via the path form: `POST /v1/api/bluesky/post-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI.  |

## Details

This endpoint returns direct replies to a specific Bluesky post based on its web URL or AT URI. Each reply entry includes the text content, author metadata, and counts for likes, quotes, replies, and reposts.

### Use cases

- Analyze audience feedback and sentiment across discussion threads.
- Track engagement metrics on responses to public announcements.
- Extract participant handles and profile identifiers from active conversations.
- Archive customer inquiries and community responses for external support logs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bluesky/post-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Bluesky post URL, e.g. "https://bsky.app/profile/bsky.app/post/3l6oveex3ii2l", or its at:// URI. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "posts": [
      {
        "authorHandle": "bsky.app",
        "authorId": "did:plc:z72i7hdynmk6r22z27h6tvur",
        "authorImage": "https://cdn.bsky.app/img/avatar/plain/did:plc:z72i7hdynmk6r22z27h6tvur/bafkreihwihm6kpd6zuwhhlro75p5qks5qtrcu55jp3gddbfjsieiv7wuka",
        "authorName": "Bluesky",
        "createdUtc": 1729148846,
        "id": "3l6ovfftinx2m",
        "likes": 3246,
        "quotes": 41,
        "replies": 63,
        "reposts": 283,
        "text": "• Anyone can create and subscribe to feeds. There are 50k+ feeds here, like posts from mutuals, news, or cat photos!\n\nbsky.app/feeds\n\n• The Discover feed sho..."
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the requested post was found. |
| `data.posts[]` | List of direct reply posts in the thread. |
| `data.posts[].id` | Record key identifier for the reply post. |
| `data.posts[].text` | Full text body of the reply post. |
| `data.posts[].authorHandle` | Bluesky handle of the account that posted the reply. |
| `data.posts[].authorId` | Decentralized identifier (DID) of the reply author. |
| `data.posts[].authorName` | Display name of the reply author. |
| `data.posts[].createdUtc` | Unix timestamp in seconds recording when the reply was posted. |
| `data.posts[].likes` | Total count of likes on the reply post. |
| `data.posts[].reposts` | Total count of reposts for the reply post. |

### Notes

- Accepts standard Bluesky post URLs (https://bsky.app/profile/.../post/...) or internal at:// URIs.
- Returns a single sample of replies for large threads, with no additional pages available.
- If the post has no responses, data.posts returns an empty list.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00085 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bluesky/post-replies.json`](../../../catalog/models/bluesky/post-replies.json) · Store page: https://www.sandbase.ai/model/bluesky/post-replies
