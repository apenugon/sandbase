# Alibaba.com Related Products API: pricing, parameters and code examples

`alibaba-com/related-products` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Frelated-products#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve recommended items associated with an Alibaba.com listing using a product identifier or page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Frelated-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba-com%2Frelated-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/related-products", "url": "1601725735477"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/related-products', {'url': '1601725735477'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("alibaba-com/related-products", {
  "url": "1601725735477"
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
	result, err := c.Run(ctx, "alibaba-com/related-products", sandbase.Params{
		"url": "1601725735477",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/alibaba-com/related-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `recommendation_type` | string |  | Keep one kind of recommendation on related_products: same_shop (more from this store), bought_together (often bought together) or shop_popular (this store's best sellers); without it all three come.  |

## Details

This endpoint returns products recommended alongside a given Alibaba.com item, such as items from the same store, frequently bought together sets, or store bestsellers. It requires a target product identifier or detail page link. Users can optionally restrict results to a specific recommendation category or limit the total item count.

### Use cases

- Discover alternative inventory options from the same vendor.
- Identify complementary goods frequently bundled with a target product.
- Track top-selling catalog items across competing supplier storefronts.
- Audit minimum order quantities and pricing spreads across related merchandise.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/related-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "1601725735477"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |
| `recommendation_type` | string | No | Keep one kind of recommendation on related_products: same_shop (more from this store), bought_together (often bought together) or shop_popular (this store's best sellers); without it all three come. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_products",
  "count": 108,
  "platform": "alibaba_intl",
  "results": [
    {
      "collected_at": "2026-12-27T09:02:03+00:00",
      "currency": "USD",
      "id": "1601397787947",
      "image_urls": [
        "https://s.alicdn.com/@sc04/kf/Heb42fed0d1e74035b00847dfc6bc6ac6c.jpg"
      ],
      "min_order_quantity": 10,
      "min_order_quantity_label": "MOQ: 10 pieces",
      "platform": "alibaba_intl",
      "price": 0.7,
      "price_label": "$0.70",
      "price_max": 0.7,
      "price_min": 0.7,
      "rank": 1,
      "recommendation_type": "same_shop",
      "title": "Luxury Mobile Phone Cases for iPhone 18 17 Pro 16 15 14 Electroplated Matte Marble Texture Case Phone for iPhone 18 Pro Max case",
      "unit": "pieces",
      "url": "https://www.alibaba.com/product-detail/Luxury-Mobile-Phone-Cases-for-iPhone_1601397787947.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of recommended products returned in the response. |
| `results[].id` | Unique numerical identifier of the recommended product. |
| `results[].title` | Title of the recommended product listing. |
| `results[].recommendation_type` | Category of recommendation, such as same_shop, bought_together, or shop_popular. |
| `results[].min_order_quantity` | Minimum unit count required to place an order. |
| `results[].price_min` | Lower bound of the unit price range. |
| `results[].price_max` | Upper bound of the unit price range. |
| `results[].image_urls[]` | Direct link to an image of the recommended product. |
| `results[].url` | Canonical Alibaba.com link to the recommended product detail page. |

### Notes

- The url input accepts either an Alibaba.com product detail link or a numeric product ID string.
- Setting recommendation_type restricts items to same_shop, bought_together, or shop_popular; omitting it returns all three categories.
- The limit parameter caps the maximum number of items returned but does not fetch additional pages beyond the initial set.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/related-products.json`](../../../catalog/models/alibaba-com/related-products.json) · Store page: https://www.sandbase.ai/model/alibaba-com/related-products
