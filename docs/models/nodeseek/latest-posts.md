# NodeSeek Latest Posts API: pricing, parameters and code examples

`nodeseek/latest-posts` · data API · NodeSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nodeseek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nodeseek%2Flatest-posts#inspect)

**Price:** $0.001188–$0.00594 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List the newest posts across NodeSeek in reverse chronological order with optional pagination. Each entry includes metadata such as post titles, excerpts, categories, and author names.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001188 |
| limit=20 | 0.001188 |
| limit=100 | 0.00594 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Flatest-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Flatest-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodeseek/latest-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nodeseek/latest-posts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nodeseek/latest-posts", {});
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
	result, err := c.Run(ctx, "nodeseek/latest-posts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nodeseek/latest-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns the most recently submitted posts across the NodeSeek platform, ordered from newest to oldest. It accepts pagination tokens and row limit parameters to browse through sequential pages. Returned rows provide post summaries, timestamps, and URLs, but omit full body text and comment threads.

### Use cases

- Track breaking discussions and technical inquiries on NodeSeek in real time.
- Ingest new community listings from the trade category to monitor hardware offers.
- Collect recent thread URLs to feed downstream tools that extract complete post bodies.
- Monitor active community member handles and their associated thread topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nodeseek/latest-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "latest_posts",
  "count": 20,
  "next_page_token": "pt1.WQTvZt5HLS_03Aaus014OhLCKQH8FvAxa2VfX9xGeOqtXCXi95dWHl-HDiCsN7o4h4iW2uzera-qnbbIkwYhS7_XpSPCcNNseaEGC2X4FZTW63fZDBMiHFeFn8ema7Osw0KzvMQZguB15ndt69yUhQGoF...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "nodeseek",
  "results": [
    {
      "author_username": "sajhdfiowq",
      "category": "daily",
      "collected_at": "2026-12-27T08:41:55+00:00",
      "excerpt": "找不到美卡😭用澳洲银行卡会比苹果礼品卡更不容易封控吗",
      "id": "1160930",
      "platform": "nodeseek",
      "posted_at": "2026-12-27T08:41:44+00:00",
      "rank": 1,
      "title": "美区claude 美区家宽 可以用澳洲银行卡付款吗",
      "url": "https://www.nodeseek.com/post-1160930-1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of post records included in the current response page. |
| `next_page_token` | Opaque token to pass into the subsequent request to fetch the next page of posts. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of posts are available. |
| `results[].id` | Unique numeric identifier for the post on NodeSeek. |
| `results[].title` | Headline or subject title of the discussion post. |
| `results[].excerpt` | Short preview snippet of the post content. |
| `results[].category` | Section or category tag assigned to the post, such as daily, tech, or trade. |
| `results[].author_username` | Username of the member who submitted the post. |
| `results[].posted_at` | Timestamp indicating when the post was submitted in ISO 8601 format. |
| `results[].url` | Web address of the thread on NodeSeek. |

### Notes

- The limit parameter accepts an integer between 1 and 100, defaulting to 20.
- To access subsequent pages, pass the returned next_page_token into page_token while leaving all other parameters unchanged.
- A pagination token remains valid for 24 hours and is absent when reaching the final page of results.
- Post bodies and replies are excluded; full content requires requesting the specific post detail using the row URL.

### Pricing

$0.001188 per block of 20 rows: the default 20 rows cost $0.001188, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nodeseek/latest-posts.json`](../../../catalog/models/nodeseek/latest-posts.json) · Store page: https://www.sandbase.ai/model/nodeseek/latest-posts
