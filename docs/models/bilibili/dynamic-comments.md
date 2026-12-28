# Bilibili Post Comments API: pricing, parameters and code examples

`bilibili/dynamic-comments` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fdynamic-comments#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List top-level comments on a Bilibili dynamic post using its URL or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fdynamic-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fdynamic-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/dynamic-comments", "url": "https://t.bilibili.com/1277450782865621011"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/dynamic-comments', {'url': 'https://t.bilibili.com/1277450782865621011'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/dynamic-comments", {
  "url": "https://t.bilibili.com/1277450782865621011"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "bilibili/dynamic-comments", sandbase.Params{
		"url": "https://t.bilibili.com/1277450782865621011",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/dynamic-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The dynamic whose comments to read: its numeric ID or a dynamic link, in the same forms as dynamic_detail. Only top-level comments come back, not nested replies. Anything else returns 422.  |
| `sort` | string |  | Comment order: hot (most liked first, the default) or latest (newest first). Keep it the same on every page.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 comments and pinned comments are only at…  |

## Details

Retrieve top-level comments for a specific Bilibili dynamic post. The endpoint accepts a post URL or dynamic ID, along with optional sorting options and page tokens. It returns comment contents, author details, like counts, and reply counts.

### Use cases

- Analyze audience sentiment and reactions on specific Bilibili posts.
- Track user feedback and common questions on announcement posts.
- Identify active community members and top commenters by engagement.
- Monitor user geographic distribution using regional IP location tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/dynamic-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://t.bilibili.com/1277450782865621011"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The dynamic whose comments to read: its numeric ID or a dynamic link, in the same forms as dynamic_detail. Only top-level comments come back, not nested replies. Anything else returns 422. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Pages hold up to 20 comments and pinned comments are only at the top of the first page; each page is one call. One order goes about 5,000 comments deep. Tokens are valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Comment order: hot (most liked first, the default) or latest (newest first). Keep it the same on every page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "dynamic_comments",
  "count": 20,
  "next_page_token": "pt1.oVmX9-eqGaAHy6_nXg5TEP9q8hWHFQk44la_fc15mk28t949cmRUxZ1MFycFzlp4vxEiWqGh9s2sCWMKKG9iAQ4P3w5Be3O2PZHVzP8pl2mg08SPhL4iYyKAIhotacjEJXpStdEbW-f5uyKGMYpUEYz-z...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "author_avatar_url": "https://i0.hdslb.com/bfs/face/3bcd3cc5d7aa4096ac2c89fb1a022e3bf6b9b997.jpg",
      "author_id": "24911832",
      "author_level": 6,
      "author_name": "薛定谔的儒雅随和",
      "author_url": "https://space.bilibili.com/24911832",
      "id": "325868313360",
      "image_urls": [
        "https://i0.hdslb.com/bfs/new_dyn/0bb9b68a520bb29b50385a94be9ba52f24911832.png"
      ],
      "ip_location": "广东",
      "is_by_uploader": false,
      "is_liked_by_uploader": false,
      "is_pinned": false,
      "like_count": 5,
      "platform": "bilibili",
      "posted_at": "2026-12-03T03:24:44+00:00",
      "reply_count": 3,
      "text": "让我想起1999的施耐德了，意难平，这个角色可以抽的吗好想要",
      "url": "https://t.bilibili.com/1277450782865621011#reply325868313360"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of comments returned in the current response page. |
| `next_page_token` | The pagination token required to fetch the next set of comments. |
| `pagination.has_more` | Indicates whether additional pages of comments are available. |
| `results[].id` | The unique identifier of the comment. |
| `results[].author_name` | The display name of the user who left the comment. |
| `results[].author_level` | The account level of the comment author on Bilibili. |
| `results[].ip_location` | The geographic region or province associated with the author's IP address. |
| `results[].like_count` | The total number of likes on the comment. |
| `results[].reply_count` | The number of direct replies attached to this top-level comment. |
| `results[].text` | The text body of the comment. |

### Notes

- Accepts either a full dynamic post link or a numeric dynamic ID.
- Returns only top-level comments and does not include nested sub-replies.
- Each page yields up to 20 comments, and page tokens expire after 24 hours.
- Sorting supports either 'hot' for most liked comments first or 'latest' for newest comments first.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/dynamic-comments.json`](../../../catalog/models/bilibili/dynamic-comments.json) · Store page: https://www.sandbase.ai/model/bilibili/dynamic-comments
