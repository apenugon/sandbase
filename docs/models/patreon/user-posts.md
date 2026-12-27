# Patreon Public Creator Posts API: pricing, parameters and code examples

`patreon/user-posts` · data API · Patreon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/patreon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=patreon%2Fuser-posts#inspect)

**Price:** from $0.002084 to $0.006252 per run, depending on parameters · **Modes:** sync

List public posts and engagement statistics for a Patreon creator using their profile handle or vanity URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "patreon/user-posts", "username": "kurzgesagt"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('patreon/user-posts', {'username': 'kurzgesagt'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("patreon/user-posts", {
  "username": "kurzgesagt"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "patreon/user-posts", sandbase.Params{
	"username": "kurzgesagt",
})
```

Same call via the path form: `POST /v1/api/patreon/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `username` | string | yes | Specifies the creator vanity slug for the profile and user_posts actions. Accepts @slug, a raw handle, or a Patreon URL containing /c/slug. Only retrieves public creator profile information, tier structures, and public…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves public post records, engagement counts, and media types for a specified Patreon creator. It requires a creator handle, vanity slug, or profile URL, along with optional parameters for pagination and page size limits.

### Use cases

- Track comment and like counts across a creator's public content history.
- Archive titles, links, and posting timestamps from public creator accounts.
- Monitor content types and upload frequency for specific creators.
- Feed public post catalogs into external creator discovery tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/patreon/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "kurzgesagt"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the creator vanity slug for the profile and user_posts actions. Accepts @slug, a raw handle, or a Patreon URL containing /c/slug. Only retrieves public creator profile information, tier structures, and public posts, without accessing gated subscriber-only content. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 20,
  "next_page_token": "pt1.VRTFaRvPHMhYTKimdKOJZC5ICeyhsntY2nRNaBsDw05SVP5xzBV_cJ4NX3O-5scomAoYDzO_wAtsUIeB8f1Jn3G7NTmrsdK9syKs9ogvfDkU_U4WjwyLT7b1H62AXn4DirK0KYD5g17aMAISi2hJcnJvr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "patreon",
  "results": [
    {
      "author_vanity": "Kurzgesagt",
      "comment_count": 6,
      "id": "178545924",
      "like_count": 81,
      "platform": "patreon",
      "post_type": "video_embed",
      "posted_at": "2026-12-17T15:02:22+00:00",
      "title": "NEW NIGHTSHIFT VIDEO: The Real Story Behind the Werewolf",
      "url": "https://www.patreon.com/Kurzgesagt/posts/new-nightshift-178545924"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of post records returned in the current response. |
| `next_page_token` | Cursor string passed to subsequent calls to retrieve the next set of posts. |
| `pagination.has_more` | Boolean indicator that signifies whether more pages are available. |
| `results[].id` | Unique identifier of the post. |
| `results[].title` | Headline or title text of the post. |
| `results[].post_type` | Format classification of the post content, such as embedded video. |
| `results[].posted_at` | Timestamp indicating when the post appeared on the creator's profile. |
| `results[].like_count` | Total count of likes on the post. |
| `results[].comment_count` | Total count of comments on the post. |
| `results[].url` | Web address leading directly to the post. |

### Notes

- Accepts handles with an '@' prefix, raw vanity slugs, or Patreon URLs containing '/c/slug'.
- Only public posts are returned; subscriber-gated content is excluded.
- The `limit` parameter accepts values between 1 and 50, defaulting to 20.
- Pagination tokens are valid for 24 hours and the final page will omit `next_page_token`.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/patreon/user-posts.json`](../../../catalog/models/patreon/user-posts.json) · Store page: https://www.sandbase.ai/model/patreon/user-posts
