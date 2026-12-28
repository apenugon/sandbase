# 1688 Must-Buy Shop Rankings API: pricing, parameters and code examples

`1688/selected-shops` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Fselected-shops#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve ranked lists of top-performing 1688 shops within a specific leaf category based on sales, repurchases, new arrivals, or quality metrics. Access shop performance statistics, operational ratings, and leading product offerings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fselected-shops#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Fselected-shops#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/selected-shops", "category_id": "122398006"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/selected-shops', {'category_id': '122398006'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/selected-shops", {
  "category_id": "122398006"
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
	result, err := c.Run(ctx, "1688/selected-shops", sandbase.Params{
		"category_id": "122398006",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/selected-shops` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rank_type` | string |  | List type: hot_sales (used when left out), repurchase, new_arrivals, quality, customization or cross_border.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 12 shops per page, at most 5 pages; each page counts as one…  |
| `category_id` | string | yes | A leaf category ID from selected_shops_categories, such as 122398006; any category works with any rank_type, and one without data returns an empty result.  |

## Details

This endpoint delivers curated rankings of top 1688 merchant stores for any designated leaf category. It requires a category identifier and supports six ranking filters, returning up to 12 stores per page with comprehensive operational metrics. Store entries include 90-day transaction indicators, service performance percentages, and top-selling product details.

### Use cases

- Identify verified high-volume suppliers in specific wholesale product niches.
- Evaluate merchant reliability through response rates, dispatch speed, and repurchase percentages.
- Track competing shops and their top-selling catalog items across different ranking criteria.
- Automate vendor discovery for cross-border and distribution sourcing operations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/selected-shops" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category_id": "122398006"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | Yes | A leaf category ID from selected_shops_categories, such as 122398006; any category works with any rank_type, and one without data returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 12 shops per page, at most 5 pages; each page counts as one call. |
| `rank_type` | string | No | List type: hot_sales (used when left out), repurchase, new_arrivals, quality, customization or cross_border. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "selected_shops",
  "count": 12,
  "next_page_token": "pt1.1Zl29Xw-vHZPXBJ3SEz038vbBytnS34JSjrwm15mXY-c2Z800ZIlkGiWNm7-GrW4YAjukH1WEAg2Pys_8SE4cPbKxkcFj2a56-M_RwQA2vDdNMWXwAgTtHKN2R_XhX4xJoRU23VArijJ3mglXbWfJD38B...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba1688",
  "results": [
    {
      "category_ids": [
        "130822220"
      ],
      "category_names": [
        "个护/家清"
      ],
      "collected_at": "2026-12-27T14:44:58+00:00",
      "cross_border_buyer_90d_count": 800,
      "cross_border_buyer_90d_count_estimated": true,
      "cross_border_buyer_90d_count_label": "800+",
      "distribution_buyer_90d_count": 3500,
      "distribution_buyer_90d_count_estimated": true,
      "distribution_buyer_90d_count_label": "3500+",
      "good_rate": 95.59,
      "good_review_90d_count": 3300,
      "good_review_90d_count_estimated": true,
      "good_review_90d_count_label": "3300+",
      "member_id": "b2b-22069570836818cda7",
      "monthly_sales_count": 100000,
      "monthly_sales_count_estimated": true,
      "monthly_sales_count_label": "10万+",
      "platform": "1688",
      "products": [
        {
          "bookmark_90d_count": 600,
          "bookmark_90d_count_label": "600+",
          "cart_add_90d_count": 4600,
          "cart_add_90d_count_label": "4600+",
          "currency": "CNY",
          "id": "820991145867",
          "image_url": "https://cbu01.alicdn.com/img/ibank/O1CN01sOuKKe1d3wtaBOmNY_!!2206957083681-0-cib.jpg",
          "price": 5.1,
          "rank": 1,
          "review_excerpt": "价格很便宜，推荐入手，客服很耐心，质量很好，发货速度很快",
          "sales_90d_count": 11000,
          "sales_90d_count_label": "1.1万+",
          "url": "https://detail.1688.com/offer/820991145867.html"
        }
      ],
      "rank": 1,
      "rank_type": "hot_sales",
      "rank_type_label": "热销榜",
      "ranked_at": "2026-12-26",
      "repeat_buyer_90d_count": 16000,
      "repeat_buyer_90d_count_estimated": true,
      "repeat_buyer_90d_count_label": "1.6万+",
      "repurchase_rate": 40.97,
      "response_rate": 97.09,
      "seller_user_id": "2206957083681",
      "shipped_within_48h_rate": 99.97,
      "shop_name": "福建植护网络科技有限公司",
      "trust_pass_years": 8,
      "url": "https://winport.m.1688.com/page/index.html?memberId=b2b-22069570836818cda7"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_name` | The registered business name of the merchant store. |
| `results[].rank` | The numerical position of the shop within the chosen ranking category. |
| `results[].monthly_sales_count` | The estimated total volume of sales completed by the store over the past 30 days. |
| `results[].repurchase_rate` | The percentage of repeat buyers for the store, expressed on a scale from 0 to 100. |
| `results[].response_rate` | The store customer service communication response rate percentage. |
| `results[].shipped_within_48h_rate` | The percentage of orders dispatched by the supplier within 48 hours. |
| `results[].products[].sales_90d_count` | The total sales unit count recorded for the featured product over the past 90 days. |
| `results[].products[].price` | The listing price of the featured store product in CNY. |
| `next_page_token` | The pagination token required to fetch the subsequent page of shop results. |

### Notes

- Rankings yield 12 shops per page for a maximum of 5 pages (up to 60 shops total).
- Pagination requires passing the exact 'next_page_token' value into 'page_token' on subsequent calls while keeping other parameters identical.
- The 'rank_type' parameter defaults to 'hot_sales' when omitted, with options for repurchase, new_arrivals, quality, customization, and cross_border.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/selected-shops.json`](../../../catalog/models/1688/selected-shops.json) · Store page: https://www.sandbase.ai/model/1688/selected-shops
