# Amazon Pharmacy Product Details API: pricing, parameters and code examples

`amazon/pharmacy-product` · data API · Amazon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon%2Fpharmacy-product#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve medication details, dosage forms, variant combinations, and supply options by ASIN.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fpharmacy-product#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon%2Fpharmacy-product#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon/pharmacy-product", "asin": "B0846GGMSS"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon/pharmacy-product', {'asin': 'B0846GGMSS'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon/pharmacy-product", {
  "asin": "B0846GGMSS"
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
	result, err := c.Run(ctx, "amazon/pharmacy-product", sandbase.Params{
		"asin": "B0846GGMSS",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon/pharmacy-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `asin` | string | yes | Parameter defines the Amazon Standard Identification Number (ASIN) of the medication. It contains 10 letters or digits. Use an ASIN from the [Amazon Pharmacy API](https://serpapi.com/amazon-pharmacy-api) or the…  |
| `language` | string |  | Parameter defines the language to use for the product page. It can be set to en_US (English, default) or es_US (Spanish, translated).  |
| `delivery_zip` | string |  | Parameter defines a five-digit US ZIP code for delivery eligibility for the default quantity. Pass it as a string to preserve leading zeroes (e.g., 02108). When omitted, product_results.delivery isn't returned.  |

## Details

Get structured medication information from Amazon Pharmacy using a 10-character ASIN. The response includes drug specifications, dosage strengths, usage instructions, side effects, and equivalent generic options. Optional parameters allow selecting the display language and providing a US postal code to check delivery availability.

### Use cases

- Compare medication strengths and form variations for a pharmaceutical item.
- Display dosage instructions and reported side effect warnings on a healthcare reference portal.
- Map brand-name prescription drugs to their equivalent generic counterparts.
- Evaluate quantity and supply duration tiers for prescription fulfillment planning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon/pharmacy-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B0846GGMSS"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | Yes | Parameter defines the Amazon Standard Identification Number (ASIN) of the medication. It contains 10 letters or digits. Use an ASIN from the [Amazon Pharmacy API](https://serpapi.com/amazon-pharmacy-api) or the returned product_results.variant_combinations to select a medication, form, and strength. |
| `language` | string | No | Parameter defines the language to use for the product page. It can be set to en_US (English, default) or es_US (Spanish, translated). |
| `delivery_zip` | string | No | Parameter defines a five-digit US ZIP code for delivery eligibility for the default quantity. Pass it as a string to preserve leading zeroes (e.g., 02108). When omitted, product_results.delivery isn't returned. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "generic_version": {
    "asin": "B08429CF3B",
    "link": "https://pharmacy.amazon.com/dp/B08429CF3B",
    "serpapi_link": "https://serpapi.com/search.json?asin=B08429CF3B&device=desktop&engine=amazon_pharmacy_product&language=en_US",
    "thumbnail": "https://m.media-amazon.com/images/I/21jAbapttrL.jpg",
    "title": "Levothyroxine"
  },
  "medication_details": [
    {
      "text": "LEVOTHYROXINE (lee voe thye ROX een) treats low thyroid levels (hypothyroidism) in your body. It works by replacing a thyroid hormone normally made by the bo...",
      "title": "About Levoxyl"
    }
  ],
  "medication_details_copyright": "Copyright Elsevier Inc.",
  "medication_details_disclaimer": "This is a summary of information about this product. It is not medical advice. Ask your health care professional for complete information about this product ...",
  "pricing_options": [
    {
      "currency": "USD",
      "extracted_insurance_estimate": 3.0,
      "extracted_retail_price": 36.3,
      "frequency": "1 per day",
      "insurance_estimate": "$3.00",
      "position": 1,
      "quantity": "30 tablets",
      "retail_price": "$36.30",
      "selected": true,
      "supply": "30 days"
    }
  ],
  "product_results": {
    "asin": "B0846GGMSS",
    "badges": [
      "Rx required"
    ],
    "description": "LEVOTHYROXINE (lee voe thye ROX een) treats low thyroid levels (hypothyroidism) in your body. It works by replacing a thyroid hormone normally made by the bo...",
    "form": "TABLET",
    "link": "https://pharmacy.amazon.com/dp/B0846GGMSS",
    "strength": "50 MCG",
    "subtitle": "Brand for Levothyroxine",
    "subtitle_links": [
      {
        "asin": "B08429CF3B",
        "link": "https://pharmacy.amazon.com/dp/B08429CF3B",
        "serpapi_link": "https://serpapi.com/search.json?asin=B08429CF3B&device=desktop&engine=amazon_pharmacy_product&language=en_US",
        "text": "Levothyroxine"
      }
    ],
    "thumbnail": "https://m.media-amazon.com/images/I/1127RDRhfdL.jpg",
    "title": "Levoxyl, 50 MCG Tablet",
    "variant_combinations": [
      {
        "asin": "B0845VCL71",
        "dimensions": {
          "form": "TABLET",
          "strength": "25 MCG"
        },
        "link": "https://pharmacy.amazon.com/dp/B0845VCL71",
        "position": 1,
        "serpapi_link": "https://serpapi.com/search.json?asin=B0845VCL71&device=desktop&engine=amazon_pharmacy_product&language=en_US"
      }
    ]
  },
  "search_metadata": {
    "amazon_pharmacy_product_url": "https://pharmacy.amazon.com/dp/B0846GGMSS?language=en_US",
    "created_at": "2026-12-27 18:33:45 UTC",
    "id": "6b315a09e3567a9d9186e483",
    "json_endpoint": "https://serpapi.com/searches/KNniswL3yZHMP_RojDM53Gj1nJwTopXEZjjaqd8nDrM/6b315a09e3567a9d9186e483.json",
    "markdown_endpoint": "https://serpapi.com/searches/KNniswL3yZHMP_RojDM53Gj1nJwTopXEZjjaqd8nDrM/6b315a09e3567a9d9186e483.md",
    "processed_at": "2026-12-27 18:33:45 UTC",
    "raw_html_file": "https://serpapi.com/searches/KNniswL3yZHMP_RojDM53Gj1nJwTopXEZjjaqd8nDrM/6b315a09e3567a9d9186e483.html",
    "status": "Success",
    "total_time_taken": 0.57
  },
  "search_parameters": {
    "asin": "B0846GGMSS",
    "device": "desktop",
    "engine": "amazon_pharmacy_product",
    "language": "en_US"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_results.title` | Full name and dosage specification of the selected medication. |
| `product_results.form` | Physical administration form of the medicine, such as tablet or capsule. |
| `product_results.strength` | Dosage strength measurement of the active ingredient. |
| `product_results.variant_combinations[]` | List of alternative form and strength configurations available for the medication. |
| `generic_version.asin` | Unique product identifier for the generic equivalent medication. |
| `medication_details[].text` | Descriptive guidance covering usage instructions, indications, or potential side effects. |
| `pricing_options[].supply` | Time duration covered by the specified package option. |
| `pricing_options[].quantity` | Total unit count or volume included in the package option. |

### Notes

- The asin parameter must be a 10-character alphanumeric identifier.
- The delivery_zip parameter requires a five-digit string to preserve leading zeros.
- Delivery information is omitted from the response when delivery_zip is not provided.
- Supported values for language are en_US and es_US.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon/pharmacy-product.json`](../../../catalog/models/amazon/pharmacy-product.json) · Store page: https://www.sandbase.ai/model/amazon/pharmacy-product
