# Flipkart Product Details API: pricing, parameters and code examples

`flipkart/product` · data API · Flipkart · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flipkart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flipkart%2Fproduct#inspect)

**Price:** $0.01 per call · **Modes:** sync

Get detailed product specifications, pricing, stock status, seller ratings, and bank offers from Flipkart using a product ID. An optional Indian ZIP code provides localized delivery dates and availability.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flipkart%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flipkart%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flipkart/product", "product_id": "MOBHQV9YCUG4ZQZK"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flipkart/product', {'product_id': 'MOBHQV9YCUG4ZQZK'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flipkart/product", {
  "product_id": "MOBHQV9YCUG4ZQZK"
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
	result, err := c.Run(ctx, "flipkart/product", sandbase.Params{
		"product_id": "MOBHQV9YCUG4ZQZK",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flipkart/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | Parameter defines the Flipkart product to get. The product ID is the pid parameter of the product's page URL on Flipkart (e.g., MOBHQV9YDG7CGRAM for…  |
| `delivery_zip` | string |  | Parameter defines the Indian ZIP code to deliver to (e.g., 110001 for New Delhi), like the delivery location selected on Flipkart. It's used for the delivery date, the availability, and the seller of the product.  |

## Details

This endpoint returns comprehensive data for an individual Flipkart product listing, including pricing breakdowns, active discounts, technical specifications, and available variants. You provide a unique Flipkart product ID and optionally an Indian ZIP code to localize inventory and delivery estimates. The response also details seller performance metrics, aggregate ratings, and bank promotional offers.

### Use cases

- Track competitor pricing and promotional discounts across various item variants.
- Verify product stock availability and estimated delivery dates for specific Indian postal codes.
- Audit seller ratings and quality scores before listing items on comparison engines.
- Extract technical specifications and manufacturer details for catalog aggregation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flipkart/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "MOBHQV9YCUG4ZQZK"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Parameter defines the Flipkart product to get. The product ID is the pid parameter of the product's page URL on Flipkart (e.g., MOBHQV9YDG7CGRAM for https://www.flipkart.com/apple-iphone-17-lavender-256-gb/p/itm5c650337c09ee?pid=MOBHQV9YDG7CGRAM), or the ISBN of a book. Product IDs are available in organic_results[].product_id of the [Flipkart Search API](https://serpapi.com/flipkart-search-api). |
| `delivery_zip` | string | No | Parameter defines the Indian ZIP code to deliver to (e.g., 110001 for New Delhi), like the delivery location selected on Flipkart. It's used for the delivery date, the availability, and the seller of the product. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "product_results": {
    "bank_offers": [
      {
        "bank": "Flipkart Axis",
        "best_value": true,
        "details": "Cashback",
        "discount": "₹4,000 off",
        "extracted_discount": 4000,
        "payment_method": "Credit Card"
      }
    ],
    "benefits": [
      "Unlock All coupon • 10% off"
    ],
    "brand": "APPLE",
    "cash_on_delivery": true,
    "categories": [
      {
        "id": "tyy",
        "link": "https://www.flipkart.com/mobiles-accessories/pr?sid=tyy&marketplace=FLIPKART",
        "name": "Mobiles & Accessories",
        "serpapi_link": "https://serpapi.com/search.json?category_id=tyy&engine=flipkart"
      }
    ],
    "delivery": "Delivery by Thursday, 31 Dec",
    "discount": "11% off",
    "emi_offers": [
      {
        "bank": "Flipkart Axis Bank",
        "best_value": true,
        "extracted_monthly_payment": 30545,
        "monthly_payment": "₹30,545/m",
        "months": 3,
        "payment_method": "Credit Card"
      }
    ],
    "extracted_discount": 11,
    "extracted_old_price": 99900,
    "extracted_price": 89100,
    "extracted_price_with_offers": 85100,
    "extracted_protect_promise_fee": 299,
    "feature_ratings": [
      {
        "name": "Camera",
        "rating": 4.7
      }
    ],
    "flipkart_assured": true,
    "highlights": [
      "256 GB ROM"
    ],
    "link": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
    "manufacturer_info": [
      {
        "name": "Generic Name",
        "value": "Mobiles"
      }
    ],
    "offers": [
      {
        "details": "Change pincode to exchange item",
        "discount": "Up to ₹63,000",
        "extracted_discount": 63000,
        "title": "Exchange offer"
      }
    ],
    "old_price": "₹99,900",
    "policies": [
      "7-day brand support"
    ],
    "price": "₹89,100",
    "price_with_offers": "₹85,100",
    "product_id": "MOBHQV9YCUG4ZQZK",
    "protect_promise_fee": "₹299",
    "rating": 4.6,
    "ratings": [
      {
        "count": 2216,
        "stars": 1
      }
    ],
    "ratings_count": 54188,
    "reviews": 3701,
    "seller": {
      "experience": "6 years with Flipkart",
      "name": "NGIVR RETAILS",
      "rating": 5.0,
      "scores": [
        {
          "name": "Product Sold",
          "value": "32K+"
        }
      ]
    },
    "specifications": [
      {
        "items": [
          {
            "name": "Battery Type",
            "value": "Lithium Ion"
          }
        ],
        "title": "Battery & Power Features"
      }
    ],
    "stock": "In stock",
    "thumbnails": [
      "https://rukminim2.flixcart.com/image/312/312/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70"
    ],
    "title": "Apple iPhone 17 (Black, 256 GB)",
    "variants": [
      {
        "items": [
          {
            "link": "https://www.flipkart.com/apple-iphone-17-black-256-gb/p/itmc61b40459dd98?pid=MOBHQV9YCUG4ZQZK",
            "name": "Black",
            "product_id": "MOBHQV9YCUG4ZQZK",
            "selected": true,
            "serpapi_link": "https://serpapi.com/search.json?engine=flipkart_product&product_id=MOBHQV9YCUG4ZQZK",
            "thumbnail": "https://rukminim2.flixcart.com/image/312/312/xif0q/mobile/2/p/o/-original-imahqvad9pbyujab.jpeg?q=70"
          }
        ],
        "title": "Color"
      }
    ],
    "videos": [
      "https://www.youtube.com/watch?v=h5b_E95zFXY"
    ],
    "warranty": [
      {
        "name": "Warranty Summary",
        "value": "Apple One (1) Year Limited Warranty"
      }
    ]
  },
  "related_product_sections": [
    {
      "items": [
        {
          "badges": [
            "Trending"
          ],
          "discount": "22% off",
          "extracted_discount": 22,
          "extracted_old_price": 22999,
          "extracted_price": 17999,
          "link": "https://www.flipkart.com/samsung-galaxy-f70e-5g-limelight-green-128-gb/p/itma4829ebb5714f?pid=MOBHQGZQZ7SXPAGZ",
          "offers": [
            "₹17,099 with Bank offer"
          ],
          "old_price": "₹22,999",
          "price": "₹17,999",
          "product_id": "MOBHQGZQZ7SXPAGZ",
          "rating": 4.1,
          "serpapi_link": "https://serpapi.com/search.json?engine=flipkart_product&product_id=MOBHQGZQZ7SXPAGZ",
          "sponsored": true,
          "thumbnail": "https://rukminim2.flixcart.com/image/312/312/xif0q/mobile/m/b/k/-resized-original-imahqmeqpkp7xvph.jpeg?q=70",
          "title": "Samsung Galaxy F70e 5G (Limelight Green, 128 GB) 4 GB RAM"
        }
      ],
      "title": "Similar Products"
    }
  ],
  "search_metadata": {
    "created_at": "2026-12-27 18:34:04 UTC",
    "flipkart_product_url": "https://www.flipkart.com/product/p/itme?pid=MOBHQV9YCUG4ZQZK",
    "id": "6b315a1cd0dfd7962df5baf4",
    "json_endpoint": "https://serpapi.com/searches/ak0qkxj81lZXzqeTXro5vxW1VKdqwfE7wkzONO5g-bs/6b315a1cd0dfd7962df5baf4.json",
    "markdown_endpoint": "https://serpapi.com/searches/ak0qkxj81lZXzqeTXro5vxW1VKdqwfE7wkzONO5g-bs/6b315a1cd0dfd7962df5baf4.md",
    "processed_at": "2026-12-27 18:34:04 UTC",
    "raw_html_file": "https://serpapi.com/searches/ak0qkxj81lZXzqeTXro5vxW1VKdqwfE7wkzONO5g-bs/6b315a1cd0dfd7962df5baf4.html",
    "status": "Success",
    "total_time_taken": 0.88
  },
  "search_parameters": {
    "engine": "flipkart_product",
    "product_id": "MOBHQV9YCUG4ZQZK"
  },
  "user_reviews": [
    {
      "author": "Ashutosh Dash",
      "iso_date": "2026-07-26T00:00:00Z",
      "rating": 5.0,
      "text": "Great phone",
      "title": "Super!"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_results.title` | Full display title of the product listing. |
| `product_results.extracted_price` | Current selling price represented as a numeric value. |
| `product_results.stock` | Current inventory status for the requested item. |
| `product_results.delivery` | Estimated delivery timeframe or date for the specified location. |
| `product_results.seller.name` | Business name of the active merchant offering the product. |
| `product_results.bank_offers[].discount` | Text description of the financial discount offered by a partner bank. |
| `product_results.variants[].items[].product_id` | Unique product identifier associated with an alternate product option. |
| `product_results.specifications[].items[]` | Key-value pairs containing technical attributes and dimensions. |

### Notes

- The product_id parameter corresponds to the pid value in a Flipkart item URL or a book ISBN.
- Passing a delivery_zip alters seller selection, product stock availability, and delivery date fields.
- Alternate options such as colors and storage capacities are listed under the variants array.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flipkart/product.json`](../../../catalog/models/flipkart/product.json) · Store page: https://www.sandbase.ai/model/flipkart/product
