# Tesco Product Details API: pricing, parameters and code examples

`tesco/product` · data API · Tesco · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tesco.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tesco%2Fproduct#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve product specifications, pricing, nutrition facts, and customer reviews from Tesco stores using a product identifier.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tesco%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tesco%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tesco/product", "product_id": "254656543"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tesco/product', {'product_id': '254656543'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tesco/product", {
  "product_id": "254656543"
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
	result, err := c.Run(ctx, "tesco/product", sandbase.Params{
		"product_id": "254656543",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tesco/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seller_id` | string |  | Parameter defines the Marketplace seller whose offer to get, for products that several sellers sell (e.g., trn:tesco:seller:uuid:ae3dd045-9b46-4334-a6d5-a6ba117be40f). It's the id of a seller in other_sellers. When the…  |
| `product_id` | string | yes | Parameter defines the Tesco product to get results for. It's the number at the end of the product page URL (e.g., 254656543 in https://www.tesco.com/shop/en-GB/products/254656543), or the product_id of a result of our…  |
| `tesco_domain` | string |  | Parameter defines the Tesco online shop to get the product from, which sets the country, language, and currency of the results. It defaults to tesco.com. Available options: tesco.com - United Kingdom (default) tesco.ie…  |

## Details

This API returns detailed product information from Tesco web storefronts, including category paths, nutritional tables, and rating distributions. Requests require a numeric product identifier and accept optional parameters for regional domains and third-party marketplace seller IDs.

### Use cases

- Track grocery shelf prices and unit measurements across different Tesco country domains.
- Extract structured nutritional tables and dietary tags for health and recipe applications.
- Analyze customer satisfaction and feedback through review ratings and review text.
- Check specific third-party marketplace seller pricing and offers on multi-seller listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tesco/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "254656543"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Parameter defines the Tesco product to get results for. It's the number at the end of the product page URL (e.g., 254656543 in https://www.tesco.com/shop/en-GB/products/254656543), or the product_id of a result of our [Tesco Search API](https://serpapi.com/tesco-search-api). |
| `tesco_domain` | string | No | Parameter defines the Tesco online shop to get the product from, which sets the country, language, and currency of the results. It defaults to tesco.com. Available options: tesco.com - United Kingdom (default) tesco.ie - Ireland nakup.itesco.cz - Czech Republic bevasarlas.tesco.hu - Hungary potravinydomov.itesco.sk - Slovakia |
| `seller_id` | string | No | Parameter defines the Marketplace seller whose offer to get, for products that several sellers sell (e.g., trn:tesco:seller:uuid:ae3dd045-9b46-4334-a6d5-a6ba117be40f). It's the id of a seller in other_sellers. When the seller doesn't sell the product, the results have the offer of the product's default seller, as on Tesco. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "product_results": {
    "badges": [
      "Aldi Price Match"
    ],
    "brand": "TESCO",
    "categories": [
      "Groceries & Essentials"
    ],
    "characteristics": [
      "Suitable for Vegetarians"
    ],
    "description": "Pasteurised homogenised semi skimmed milk.\nWE PROMISE Farmers in our sustainable dairy group are paid fairly for every pint of milk Every pint is 100% Britis...",
    "extracted_price": 1.75,
    "extracted_price_unit": 0.77,
    "gtin": "05000436589457",
    "guideline_daily_amounts": {
      "items": [
        {
          "name": "Energy",
          "percent": 5.0,
          "value": "419kJ 100kcal"
        }
      ],
      "title": "Per 200ml"
    },
    "images": [
      "https://digitalcontent.api.tesco.com/v2/media/ghs/07531d6d-8bf2-41b5-a5ad-e2ae0a71f2b3/17233543-2c5b-4a06-a0ab-cfdbddcd488e_2028878860.jpeg"
    ],
    "link": "https://www.tesco.com/shop/en-GB/products/254656543",
    "net_contents": "2.272L e / 4 pints",
    "number_of_uses": "approx. 11 Servings",
    "nutrition": {
      "headers": [
        "Per 100ml"
      ],
      "rows": [
        {
          "name": "Energy",
          "values": [
            "209kJ / 50kcal"
          ]
        }
      ]
    },
    "origin": [
      {
        "title": "Produce of",
        "value": "Produced in the U.K., using milk from the U.K."
      }
    ],
    "pack_size": "2.272L",
    "price": "£1.75",
    "price_unit": "£0.77/litre",
    "product_id": "254656543",
    "rating": 4.0,
    "recycling": "Bottle. Recycle",
    "reviews": 724,
    "storage": "Keep refrigerated. Once opened, best within 5 days. Keep upright.",
    "thumbnail": "https://digitalcontent.api.tesco.com/v2/media/ghs/07531d6d-8bf2-41b5-a5ad-e2ae0a71f2b3/17233543-2c5b-4a06-a0ab-cfdbddcd488e_2028878860.jpeg?h=225&w=225",
    "title": "Tesco British Semi Skimmed Milk 2.272L, 4 Pints"
  },
  "reviews_results": {
    "ratings": [
      {
        "count": 84,
        "stars": 1
      }
    ],
    "reviews": [
      {
        "date": "2026-12-20T18:57:33.426Z",
        "rating": 5,
        "text": "It's milk!!!",
        "title": "Use Whoosh!"
      }
    ]
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:35:01 UTC",
    "id": "6b315a55a6ff7d1d5e8dd52e",
    "json_endpoint": "https://serpapi.com/searches/Zcvwm_Dj5TiQxesgKgVIwszTONCEupuqzmN-HtEEfCo/6b315a55a6ff7d1d5e8dd52e.json",
    "markdown_endpoint": "https://serpapi.com/searches/Zcvwm_Dj5TiQxesgKgVIwszTONCEupuqzmN-HtEEfCo/6b315a55a6ff7d1d5e8dd52e.md",
    "prettify_html_file": "https://serpapi.com/searches/Zcvwm_Dj5TiQxesgKgVIwszTONCEupuqzmN-HtEEfCo/6b315a55a6ff7d1d5e8dd52e.prettify",
    "processed_at": "2026-12-27 18:35:01 UTC",
    "raw_html_file": "https://serpapi.com/searches/Zcvwm_Dj5TiQxesgKgVIwszTONCEupuqzmN-HtEEfCo/6b315a55a6ff7d1d5e8dd52e.html",
    "status": "Success",
    "tesco_product_url": "https://www.tesco.com/shop/en-GB/products/254656543",
    "total_time_taken": 0.96
  },
  "search_parameters": {
    "engine": "tesco_product",
    "product_id": "254656543",
    "tesco_domain": "tesco.com"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_results.title` | The full commercial name of the product. |
| `product_results.extracted_price` | The numeric sales price of the product. |
| `product_results.price_unit` | The standard price per unit volume or weight. |
| `product_results.categories[]` | A category level classifying the product within Tesco catalog navigation. |
| `product_results.nutrition.rows[].name` | The nutrient name displayed in the product nutrition breakdown table. |
| `product_results.rating` | The average customer star rating for the product. |
| `reviews_results.ratings[].count` | The total number of customer reviews submitted for a specific star rating level. |
| `reviews_results.reviews[].text` | The written content of an individual customer review. |

### Notes

- The product_id corresponds to the numeric string located at the end of a standard Tesco product page URL.
- Available tesco_domain values cover online stores in the United Kingdom, Ireland, Czech Republic, Hungary, and Slovakia.
- Specifying a seller_id retrieves an offer from that merchant, or falls back to the default listing seller if unavailable.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tesco/product.json`](../../../catalog/models/tesco/product.json) · Store page: https://www.sandbase.ai/model/tesco/product
