# Tokopedia Related Products API: pricing, parameters and code examples

`tokopedia/related-products` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Frelated-products#inspect)

**Price:** $0.004313 per run in this example (actual price may vary) · **Modes:** sync

Retrieve recommended and similar items displayed on a Tokopedia product listing using a product ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004313 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004313)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Frelated-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Frelated-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/related-products", "product_id": "100520424370"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/related-products', {'product_id': '100520424370'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/related-products", {
  "product_id": "100520424370"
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
	result, err := c.Run(ctx, "tokopedia/related-products", sandbase.Params{
		"product_id": "100520424370",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/related-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `placement` | string |  | Which recommendations: same_shop (default) for other products of the same store, similar for the same kind of product, mostly from other stores.  |
| `product_id` | string | yes | A product number such as 100520424370, the id on product rows.  |

## Details

This endpoint retrieves product recommendations shown on a Tokopedia item page, including items from the same store or similar items across other stores. Requests require a numeric product ID and optionally accept a recommendation placement type and a result limit. Each call yields up to 12 items with ratings, pricing, and shop details.

### Use cases

- Compare alternative product options and substitute items across different Tokopedia sellers.
- Analyze cross-selling catalogs from the same merchant store.
- Track competing product pricing and discount strategies within identical categories.
- Extract related merchandise data to build automated catalog recommendation models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/related-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "100520424370"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | A product number such as 100520424370, the id on product rows. |
| `placement` | string | No | Which recommendations: same_shop (default) for other products of the same store, similar for the same kind of product, mostly from other stores. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_products",
  "count": 12,
  "platform": "tokopedia",
  "results": [
    {
      "category_id": "565",
      "category_name": "Earphone",
      "collected_at": "2026-12-27T08:45:54+00:00",
      "currency": "IDR",
      "discount_percent": 70,
      "id": "102364086015",
      "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/f628d30793864b9ea1adcf5c6aca3305~tplv-aphluv4xwc-white-pad-v1:200:200.jpeg?lk3s=67a...",
      "is_in_stock": true,
      "original_price": 399000,
      "platform": "tokopedia",
      "price": 118900,
      "product_key": "ky-x55-earphone-tidur-ky66-earphone-jepit-desain-c-bridge-teknologi-mendengarkan-telinga-terbuka-kualitas-suara-hifi-tahan-air-ipx5-1732733380402120480",
      "rank": 1,
      "rating_score": 5,
      "review_count": 177,
      "sales_count_label": "750+ terjual",
      "shop_domain": "ky-fast-indonesia",
      "shop_id": "7496156860489960224",
      "shop_url": "https://www.tokopedia.com/ky-fast-indonesia",
      "title": "KY X55 Earphone Tidur+ KY66 Earphone Jepit, Desain C-bridge, Teknologi Mendengarkan Telinga Terbuka, Kualitas Suara HiFi, Tahan Air IPX5",
      "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-ky66-earphone-jepit-desain-c-bridge-teknologi-mendengarkan-telinga-terbuka-kualitas-suara-h..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of recommendation items returned in the response. |
| `results[].id` | The unique numeric identifier of the recommended product. |
| `results[].title` | The title of the product listing. |
| `results[].price` | The current selling price of the item in Indonesian Rupiah. |
| `results[].original_price` | The base price of the item prior to discounts in Indonesian Rupiah. |
| `results[].discount_percent` | The percentage discount applied to the item. |
| `results[].rating_score` | The average customer review score for the item. |
| `results[].sales_count_label` | The display text indicating the volume of units sold. |
| `results[].shop_id` | The unique identifier of the merchant store offering the item. |

### Notes

- The endpoint returns at most 12 recommendations per request and does not support pagination.
- The placement parameter accepts same_shop for items from the same store or similar for related items from other stores.
- The limit parameter truncates the output array to a specified maximum count without retrieving additional records.
- Fields such as shop_name and location appear only when requesting the similar placement.

### Pricing

$0.004313 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/related-products.json`](../../../catalog/models/tokopedia/related-products.json) · Store page: https://www.sandbase.ai/model/tokopedia/related-products
