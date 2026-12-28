# Eastmoney Guba Stock Forum Posts API: pricing, parameters and code examples

`guba/stock-posts` · data API · Eastmoney Guba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eastmoney-guba.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=guba%2Fstock-posts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List user discussions and metrics from a specific Eastmoney Guba stock forum using a stock or index code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=guba%2Fstock-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=guba%2Fstock-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "guba/stock-posts", "stock_code": "600519"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('guba/stock-posts', {'stock_code': '600519'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("guba/stock-posts", {
  "stock_code": "600519"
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
	result, err := c.Run(ctx, "guba/stock-posts", sandbase.Params{
		"stock_code": "600519",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/guba/stock-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Optional order: default (latest reply, the default), newest (latest posted) or hot.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |
| `stock_code` | string | yes | A stock or forum code: A shares such as 600519 or 000001, index forums such as zssh000001, Hong Kong such as hk00700, US such as usNVDA.  |

## Details

This endpoint returns forum discussions for Chinese A-shares, Hong Kong equities, US stocks, and market indices on Eastmoney Guba. It provides post titles, URLs, author identifiers, view counts, and engagement metrics. A valid stock or forum code is required, along with an optional sort order.

### Use cases

- Track retail investor sentiment and message volume for specific equity tickers.
- Monitor trending topics and breaking news discussed in community forums.
- Identify influential authors and frequent contributors within a stock community.
- Aggregate comment activity and reply timestamps to evaluate engagement trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/guba/stock-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"stock_code": "600519"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `stock_code` | string | Yes | A stock or forum code: A shares such as 600519 or 000001, index forums such as zssh000001, Hong Kong such as hk00700, US such as usNVDA. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |
| `sort` | string | No | Optional order: default (latest reply, the default), newest (latest posted) or hot. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "stock_posts",
  "count": 85,
  "next_page_token": "pt1.U8CAt9DgfgtuQyIVJfPD5dDN3IIRZsVsgYZLhN9eXlbXXxDnVoVhh2hqaI-xRNulcBQ_t1DQDy2sTz3xhtiO0uqrUxbThjdhABBfgXlV0sqmYkS2v63pxCQ1DxDh4YRDUzlD5InT0e9zC82_neuTuosMz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "guba",
  "results": [
    {
      "author_id": "7344113638256342",
      "author_name": "贵州茅台资讯",
      "collected_at": "2026-12-27T08:39:57+00:00",
      "comment_count": 2,
      "forward_count": 0,
      "id": "1815216982",
      "last_reply_at": "2026-12-27T05:46:16+00:00",
      "platform": "guba",
      "post_type": 1,
      "published_at": "2026-12-26T13:55:50+00:00",
      "rank": 1,
      "stock_code": "600519",
      "stock_name": "贵州茅台",
      "title": "美军军舰被拍摄到出现在古巴近海；个人所得税APP，更名了；茅台酒代售制“赛马”规则发布；娃哈哈发布下沙基地复工复产通知丨每经晚参",
      "total_count": 991096,
      "url": "https://guba.eastmoney.com/news,600519,1815216982.html",
      "view_count": 1084
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the forum post. |
| `results[].title` | The headline or title of the discussion post. |
| `results[].stock_code` | The ticker symbol or index code representing the forum. |
| `results[].stock_name` | The official name of the stock or index forum. |
| `results[].author_name` | The display name of the post author. |
| `results[].published_at` | The UTC timestamp indicating when the post was first shared. |
| `results[].last_reply_at` | The UTC timestamp of the most recent response to the post. |
| `results[].view_count` | The total view count recorded for the post. |
| `results[].comment_count` | The number of comments attached to the post. |
| `next_page_token` | A token to pass into page_token on the following call to retrieve the next page. |

### Notes

- Accepts A-share codes (such as 600519), Hong Kong codes (such as hk00700), US codes (such as usNVDA), and index forums (such as zssh000001).
- The sort parameter accepts 'default' (latest reply), 'newest' (latest post date), or 'hot'.
- Responses include roughly 80 to 85 results per page; provide next_page_token as page_token on the next call until no token is returned.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/guba/stock-posts.json`](../../../catalog/models/guba/stock-posts.json) · Store page: https://www.sandbase.ai/model/guba/stock-posts
