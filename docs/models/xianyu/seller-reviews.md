# Xianyu Seller Reviews API: pricing, parameters and code examples

`xianyu/seller-reviews` · data API · Xianyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xianyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xianyu%2Fseller-reviews#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List reviews received by a Xianyu seller along with author details, impression tags, and review tab counts using a seller ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fseller-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Fseller-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/seller-reviews", "seller_id": "https://www.goofish.com/personal?userId=3575855987"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xianyu/seller-reviews', {'seller_id': 'https://www.goofish.com/personal?userId=3575855987'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xianyu/seller-reviews", {
  "seller_id": "https://www.goofish.com/personal?userId=3575855987"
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
	result, err := c.Run(ctx, "xianyu/seller-reviews", sandbase.Params{
		"seller_id": "https://www.goofish.com/personal?userId=3575855987",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xianyu/seller-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `filter` | string |  | Which review tab: all (the default), positive, with_photos, from_buyers or from_sellers. There are no neutral or negative tabs. Keep it unchanged while paging.  |
| `seller_id` | string | yes | The Xianyu seller: a numeric seller ID (the seller_id returned by item_detail and seller_items) or a seller profile link https://www.goofish.com/personal?userId=<digits>. Other forms return 422; a seller that does not…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 reviews per page. Each page is one call; the last page…  |

## Details

Retrieve paginated reviews for a specific Xianyu seller, including review content, author role, timestamps, and seller replies. The endpoint accepts a numeric seller ID or profile URL, with optional filtering by review category. Results include aggregate review metrics and tab counts alongside individual feedback entries.

### Use cases

- Evaluate seller reputation and feedback sentiment before placing an order.
- Monitor incoming buyer feedback and seller responses on specific storefronts.
- Extract common impression tags to understand recurring service strengths or flaws.
- Audit reviewer locations and roles across high-volume sellers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xianyu/seller-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "https://www.goofish.com/personal?userId=3575855987"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | The Xianyu seller: a numeric seller ID (the seller_id returned by item_detail and seller_items) or a seller profile link https://www.goofish.com/personal?userId=<digits>. Other forms return 422; a seller that does not exist returns an empty result. |
| `filter` | string | No | Which review tab: all (the default), positive, with_photos, from_buyers or from_sellers. There are no neutral or negative tabs. Keep it unchanged while paging. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 reviews per page. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_reviews",
  "count": 20,
  "next_page_token": "pt1.flCyjmXFqtq1Fc4OAeivroSia4b8uxsvsIH8QZ9j7y6CxIEQJ7Vv2kAD-hSChZ5FZ6PYBhismogdR_pxqUhe2mlJL0sZ0ydMJM-orqNCWjurE6zU0U1pcpiwSsxkm68smP0FkxCELX7IESmg0GkU7A9W7...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "xianyu",
  "results": [
    {
      "author_avatar_url": "https://gw.alicdn.com/imgextra/i3/O1CN01TkxGsc1m4hr1OhRO5_!!6000000004901-2-tps-120-120.png",
      "author_name": "匿名用户",
      "author_role": "buyer",
      "collected_at": "2026-12-27T15:01:06+00:00",
      "id": "41498752902",
      "impression_tags": [
        {
          "count": 17,
          "name": "描述真实"
        }
      ],
      "ip_location": "中国黑龙江省",
      "is_positive": true,
      "platform": "xianyu",
      "posted_at": "2026-12-01T02:07:11+00:00",
      "rank": 1,
      "review_tabs": [
        {
          "filter": "all",
          "name": "全部"
        }
      ],
      "review_total_count": 149,
      "seller_id": "3575855987",
      "text": "不错的卖家，服务周到细致！"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique platform identifier for the review. |
| `results[].seller_id` | Numeric platform identifier of the reviewed seller. |
| `results[].text` | Text content of the review. |
| `results[].is_positive` | Flag indicating whether the review is positive. |
| `results[].author_name` | Display name of the user who posted the review. |
| `results[].author_role` | Role of the reviewer in relation to the seller, such as buyer. |
| `results[].ip_location` | Geographic location of the reviewer at the time of posting. |
| `results[].review_total_count` | Total count of reviews recorded for the seller. |
| `results[].impression_tags[].name` | Label describing a specific feedback impression trait. |
| `next_page_token` | Token used to retrieve the next page of results. |

### Notes

- Accepts either a numeric seller ID or a complete profile URL in the format https://www.goofish.com/personal?userId=<digits>; invalid formats return HTTP 422.
- Non-existent sellers return an empty result list rather than an error.
- Returns up to 20 reviews per call; pass next_page_token back into page_token to fetch successive pages.
- Available filter options are all, positive, with_photos, from_buyers, and from_sellers.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xianyu/seller-reviews.json`](../../../catalog/models/xianyu/seller-reviews.json) · Store page: https://www.sandbase.ai/model/xianyu/seller-reviews
