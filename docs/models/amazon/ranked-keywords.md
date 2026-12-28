# Amazon Product Ranked Keywords API: pricing, parameters and code examples

`amazon/ranked-keywords` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Franked-keywords#inspect)

**Price:** $0.42–$2.1 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List search keywords for which a specific Amazon product ranks using its ASIN.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.42 |
| limit=20 | 0.42 |
| limit=100 | 2.1 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.42 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Franked-keywords#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Franked-keywords#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/ranked-keywords", "asin": "B0C2JXSHSK"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/ranked-keywords', {'asin': 'B0C2JXSHSK'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/ranked-keywords", {
  "asin": "B0C2JXSHSK"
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
	result, err := c.Run(ctx, "amazon/ranked-keywords", sandbase.Params{
		"asin": "B0C2JXSHSK",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/ranked-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asin` | string | yes | One Amazon ASIN for ranked_keywords or product_competitors: 10 uppercase letters or digits, such as B0C2JXSHSK. Lists and comma-separated ASINs are rejected. Only the US marketplace (amazon.com) is covered, so an ASIN…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token for ranked_keywords. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds 20 keywords and counts…  |

## Details

This endpoint returns search terms where an Amazon product appears in search results, including organic and sponsored rank positions. It requires a single 10-character US marketplace ASIN. Optional parameters manage pagination tokens and page row limits.

### Use cases

- Track organic and sponsored search ranking positions for specific product ASINs.
- Discover search terms that drive visibility to competitor listings.
- Monitor search rank placement and estimated search volume for targeted catalog items.
- Audit total keyword coverage for products listed on amazon.com.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/ranked-keywords" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B0C2JXSHSK"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | Yes | One Amazon ASIN for ranked_keywords or product_competitors: 10 uppercase letters or digits, such as B0C2JXSHSK. Lists and comma-separated ASINs are rejected. Only the US marketplace (amazon.com) is covered, so an ASIN from another store returns no data. |
| `page_token` | string | No | Page token for ranked_keywords. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds 20 keywords and counts as one call. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ranked_keywords",
  "count": 20,
  "next_page_token": "pt1.g6ZIeM3eE5kRROnwWwa1Q_J5I5cNAporahGt_yhmtE3rpvPbjx0a8YdnYNXc5-zrhKLIwEj8tYSkery8zO8_Mhq1WxqRoG1dJaZ5YSz6-oSBYjjxHzxPJkSbjjKZzMEy6AKB1A1kBermyWdp6b7uXWRQ1...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "amazon",
  "results": [
    {
      "asin": "B0C2JXSHSK",
      "currency": "USD",
      "image_url": "https://m.media-amazon.com/images/I/715DFJx0+qL._AC_UL640_QL65_.jpg",
      "is_amazon_choice": false,
      "is_bestseller": false,
      "keyword": "shoes adidas women pink",
      "platform": "amazon",
      "price": 63.07,
      "ranked_at": "2026-11-18T08:53:27+00:00",
      "rating": 4,
      "rating_count": 10500,
      "rating_scale": 5,
      "result_type": "sponsored",
      "result_type_rank": 1,
      "search_rank": 4,
      "search_result_count": 5266,
      "search_volume": 0,
      "title": "adidas Women's VL Court 3.0 Sneakers | Casual Shoes, Skateboarding-Inspired, Low-Cut, T-Toe, Lace Closure, Lightweight Cushioning, Standard Fit, For Everyday...",
      "total_keywords": 4088,
      "url": "https://www.amazon.com/adidas-Skateboarding-Inspired-Lightweight-Cushioning-Standard/dp/B0C2JXSHSK/ref=sxin_15_sbv_search_btf"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].keyword` | The search term for which the product appears in search results. |
| `results[].search_rank` | The overall position of the product in search results for the keyword. |
| `results[].result_type` | The listing placement classification, such as sponsored. |
| `results[].result_type_rank` | The position of the product within its specific result classification. |
| `results[].search_volume` | The estimated search query volume for the keyword. |
| `results[].search_result_count` | The total number of search results returned for the query. |
| `results[].total_keywords` | The total number of ranking keywords detected for the ASIN. |
| `next_page_token` | The pagination token required to retrieve the next set of results. |

### Notes

- Only 10-character alphanumeric ASINs from the US marketplace (amazon.com) return data.
- Pass next_page_token into page_token to retrieve subsequent results; tokens expire after 24 hours.
- The limit parameter accepts an integer between 1 and 100, defaulting to 20.

### Pricing

$0.42 per block of 20 rows: the default 20 rows cost $0.42, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/ranked-keywords.json`](../../../catalog/models/amazon/ranked-keywords.json) · Store page: https://www.sandbase.ai/model/amazon/ranked-keywords
