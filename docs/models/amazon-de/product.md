# Amazon Germany Product API: pricing, parameters and code examples

`amazon-de/product` · data API · Amazon Germany · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon-germany.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon-de%2Fproduct#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have an ASIN or an amazon.de product URL and need the visible listing facts in one call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-de/product", "asin": "B07CNDW1TW"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-de/product', {'asin': 'B07CNDW1TW'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon-de/product", {
  "asin": "B07CNDW1TW"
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
	result, err := c.Run(ctx, "amazon-de/product", sandbase.Params{
		"asin": "B07CNDW1TW",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon-de/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.de product URL (/dp/ASIN, /-/en/dp/ASIN, /gp/product/ASIN or /gp/aw/d/ASIN). Supply this or asin.  |
| `asin` | string |  | 10-character Amazon ASIN. Pattern: ^[A-Za-z0-9]{10}$.  |
| `language` | string |  | Storefront copy language (amazon.de `language` parameter). Default German.  |

## Details

Returns product listing details from amazon.de for a given ASIN or product URL. Data includes title, pricing, buy-box seller and fulfillment information, product specifications, images, bestseller ranks, review distributions, and variation options. Prices and availability reflect delivery to Berlin postcode 10115.

### Use cases

- Extract current buy-box price and fulfillment status for product monitoring.
- Ingest product specifications, feature bullets, and images for catalog enrichment.
- Track category bestseller rankings and review sentiment for competitive analysis.
- Map ASIN variation matrices across attributes such as size or style.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-de/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B07CNDW1TW"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | 10-character Amazon ASIN. Pattern: ^[A-Za-z0-9]{10}$. |
| `language` | string | No | Storefront copy language (amazon.de `language` parameter). Default German. |
| `url` | string | No | HTTPS amazon.de product URL (/dp/ASIN, /-/en/dp/ASIN, /gp/product/ASIN or /gp/aw/d/ASIN). Supply this or asin. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B07CNDW1TW",
  "availability_text": null,
  "bestseller_ranks": [
    {
      "category": "Baumarkt",
      "rank": 49452,
      "url": "https://www.amazon.de/gp/bestsellers/diy/ref=pd_zg_ts_diy"
    }
  ],
  "byline": null,
  "delivery_location": {
    "city": "Berlin",
    "country": "DE",
    "postcode": "10115"
  },
  "features": [
    "Hohe Langlebigkeit: Beim Schleifen wird aufgrund der speziellen Klebkraft der Körnung Bruch und Verlust reduziert"
  ],
  "fulfilled_by_amazon": true,
  "language": "de-de",
  "marketplace": "amazon.de",
  "observed_at_ms": 1798333103083,
  "overview": [
    {
      "name": "Größe",
      "value": "80"
    }
  ],
  "package_contents": [
    "1 x Schleifpapier C420 Standard for Wood and Paint – 230 x 280 mm, Körnung P80"
  ],
  "parent_asin": "B0H25PL212",
  "photos": [
    {
      "thumbnail_url": "https://m.media-amazon.com/images/I/51P4tb33lqL._SX38_SY50_CR,0,0,38,50_.jpg",
      "url": "https://m.media-amazon.com/images/I/A1GXsgco1FL._SL1500_.jpg"
    }
  ],
  "price": {
    "amount": 0.28,
    "currency": "EUR",
    "display": "0,28 €"
  },
  "review_summary": {
    "count_text": "(84)",
    "histogram": [
      {
        "percent": 64,
        "stars": 5
      }
    ],
    "rating": 4.1,
    "rating_count": 84,
    "rating_text": "4,1 von 5 Sternen"
  },
  "seller": "Amazon",
  "seller_id": null,
  "ships_from": "Amazon",
  "sold_by_amazon": true,
  "specifications": [
    {
      "name": "Marke",
      "value": "Bosch"
    }
  ],
  "title": "Bosch Professional 1x Schleifpapier C420 Standard for Wood and Paint (Holz und Farbe, 230 x 280 mm, Körnung P80, Zubehör Schwingschleifer)",
  "url": "https://www.amazon.de/dp/B07CNDW1TW",
  "variations": {
    "dimensions": [
      {
        "key": "size_name",
        "label": "Größe",
        "values": [
          "40"
        ]
      }
    ],
    "variants": [
      {
        "asin": "B07CNDVV31",
        "attributes": {
          "size_name": "180",
          "style_name": "180"
        },
        "selected": false,
        "url": "https://www.amazon.de/dp/B07CNDVV31"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `asin` | The 10-character Amazon Standard Identification Number for the listing. |
| `price.amount` | Numeric price displayed on the buy-box in the specified currency. |
| `price.currency` | Three-letter ISO currency code for the displayed price, such as EUR. |
| `bestseller_ranks[].rank` | Numeric sales rank within the associated Amazon category. |
| `bestseller_ranks[].category` | Category name for which the sales rank is measured. |
| `review_summary.rating` | Average customer star rating out of 5.0. |
| `review_summary.histogram[].percent` | Percentage share of total reviews corresponding to a specific star rating level. |
| `variations.variants[].asin` | ASIN corresponding to an individual product variation option. |
| `photos[].url` | Full-resolution URL of the product image. |
| `specifications[].value` | Value for a specific product specification or technical attribute. |

### Notes

- Requests require either a 10-character `asin` matching `^[A-Za-z0-9]{10}$` or a valid amazon.de HTTPS product `url`.
- All pricing, seller information, and delivery availability correspond specifically to delivery address postcode 10115 in Berlin, Germany.
- Optional `language` parameter defaults to German (`de_DE`) but accepts standard storefront locale codes.
- To view competing sellers and non-buy-box merchants, use [amazon-de/offers](/apis/amazon-de/offers).
- Data comes from Amazon Germany and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-de/product.json`](../../../catalog/models/amazon-de/product.json) · Store page: https://www.sandbase.ai/model/amazon-de/product
