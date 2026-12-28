# Alibaba.com Seller Search API: pricing, parameters and code examples

`alibaba-com/supplier-search` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fsupplier-search#inspect)

**Price:** $0.025917 per run in this example (actual price may vary) · **Modes:** sync

Search Alibaba.com sellers and suppliers by English product terms or company names. Returns shop profiles, ratings, verification badges, factory metrics, and sample products.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025917 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025917)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fsupplier-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Fsupplier-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/supplier-search", "keyword": "yoga mat"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/supplier-search', {'keyword': 'yoga mat'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/supplier-search", {
  "keyword": "yoga mat"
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
	result, err := c.Run(ctx, "alibaba-com/supplier-search", sandbase.Params{
		"keyword": "yoga mat",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/supplier-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search…  |
| `page_token` | string |  | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has…  |
| `shop_rating_min` | string |  | Keep sellers whose store rating out of 5 is at least this; the platform's steps on supplier_search are 4, 4.5 and 5.  |
| `shop_is_verified` | string |  | Pass true to keep only Verified sellers (factory inspected).  |
| `shop_country_code` | string |  | Keep sellers in this country, as a two-letter code such as CN, US, IN or VN. Any two-letter ISO 3166-1 country code is accepted.  |
| `shop_certification` | string |  | Keep sellers holding this management system certificate, such as ISO, BSCI, SEDEX or FSC.  |
| `shop_is_verified_pro` | string |  | Pass true to keep only Verified PRO sellers.  |
| `product_certification` | string |  | Keep products, or on supplier_search sellers, with this product certificate, such as CE, FCC, RoHS or UKCA.  |

## Details

This API retrieves Alibaba.com suppliers matching a specified product term or company name. Results return company identifiers, store links, performance metrics, facility details, and representative product listings. Optional filters restrict matches by country code, minimum rating, verification tier, and certifications.

### Use cases

- Locate verified factories producing specific merchandise categories.
- Evaluate manufacturer operational size using factory area and employee counts.
- Filter international suppliers by ISO, BSCI, CE, or RoHS certifications.
- Compare vendor reliability using store review scores and on-time delivery rates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/supplier-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "yoga mat"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search one store on shop_products, and an optional filter on buying_requests. |
| `page_token` | string | No | Page token for the paged lists. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. Pages hold 48 products on search and category_products, 20 on image_search, reviews, shop_reviews, supplier_search and buying_requests, and 16 on shop_products. |
| `product_certification` | string | No | Keep products, or on supplier_search sellers, with this product certificate, such as CE, FCC, RoHS or UKCA. |
| `shop_certification` | string | No | Keep sellers holding this management system certificate, such as ISO, BSCI, SEDEX or FSC. |
| `shop_country_code` | string | No | Keep sellers in this country, as a two-letter code such as CN, US, IN or VN. Any two-letter ISO 3166-1 country code is accepted. |
| `shop_is_verified` | string | No | Pass true to keep only Verified sellers (factory inspected). |
| `shop_is_verified_pro` | string | No | Pass true to keep only Verified PRO sellers. |
| `shop_rating_min` | string | No | Keep sellers whose store rating out of 5 is at least this; the platform's steps on supplier_search are 4, 4.5 and 5. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "supplier_search",
  "count": 20,
  "next_page_token": "pt1.zxxkS0I_YJ4E55Yjwm41wrz1UqNgsbrFGF31BBcJtgXm0Lof1YRb-PlkpOU7M-tNNLn52hZg2SiKmaiC5qwJJb1ysx_0HQZ7s0j3dYLkVnbE0jrLgSAMBIWmrGcOpsJSsDR7eouH-dOFieC-vPbkKzhNP...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "alibaba_intl",
  "results": [
    {
      "ability_tags": [
        "Cross-category consolidation"
      ],
      "certification_names": [],
      "collected_at": "2026-12-27T09:02:16+00:00",
      "company_id": "282993354",
      "country_code": "CN",
      "customization_options": [
        "natural rubber"
      ],
      "employee_count": 10,
      "employee_count_estimated": true,
      "employee_count_label": "10+",
      "factory_area_m2": 160,
      "factory_area_m2_estimated": true,
      "factory_area_m2_label": "160+",
      "half_year_sales_amount_label": "$200K − $500K",
      "image_urls": [
        "https://s.alicdn.com/@sc04/kf/H1c4024b724104ca28e01a0427e22f8ece.jpg"
      ],
      "is_factory": true,
      "is_gold_supplier": true,
      "is_sponsored": true,
      "is_verified": true,
      "is_verified_pro": false,
      "join_years": 4,
      "location": "Fujian",
      "logo_url": "https://sc02.alicdn.com/kf/Hec2dd23df4f244caac8db54391d14657s.jpg",
      "main_products": [
        "Yoga Mats"
      ],
      "on_time_delivery_rate": 92,
      "platform": "alibaba_intl",
      "products": [
        {
          "id": "1601850712104",
          "image_url": "https://s.alicdn.com/@sc04/kf/H49d21f77550c48df8db46bc55115ee24X.jpg",
          "min_order_quantity_label": "Min. order: 500 pieces",
          "price_label": "$6.90-9.90",
          "url": "https://www.alibaba.com/product-detail/Custom-Logo-Oval-Shaped-Arch-Custom_1601850712104.html"
        }
      ],
      "rank": 1,
      "rating": 4.6,
      "rating_scale": 5,
      "repurchase_rate": 20,
      "response_time_label": "≤4h",
      "review_count": 11,
      "shop_id": "shengdeproduct",
      "shop_name": "Fuqing Shengde Ruibo Technology Co., Ltd.",
      "url": "https://shengdeproduct.en.alibaba.com/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_id` | The unique store handle used in the seller's storefront URL. |
| `results[].shop_name` | The registered legal business name of the seller. |
| `results[].country_code` | The two-letter ISO country code where the seller is based. |
| `results[].is_verified` | Indicates whether the seller completed third-party facility inspection verification. |
| `results[].rating` | The seller's aggregate store rating out of 5. |
| `results[].on_time_delivery_rate` | The percentage of shipments delivered within the promised schedule. |
| `results[].factory_area_m2` | The reported or estimated factory floor size in square meters. |
| `results[].products[].id` | The platform identifier for a featured item from this seller. |
| `next_page_token` | The cursor string to provide in page_token to retrieve the subsequent page of sellers. |

### Notes

- Responses return up to 20 sellers per call, with typical response times ranging from 10 to 35 seconds.
- Pagination requires copying the next_page_token value into the page_token parameter for subsequent requests while keeping other parameters identical.
- Minimum store ratings accept values of 4, 4.5, or 5 via shop_rating_min.
- Country filtering accepts two-letter ISO 3166-1 alpha-2 codes via shop_country_code.

### Pricing

$0.025917 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/supplier-search.json`](../../../catalog/models/alibaba-com/supplier-search.json) · Store page: https://www.sandbase.ai/model/alibaba-com/supplier-search
