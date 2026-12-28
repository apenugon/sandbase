# Product Recalls EU Safety Alerts API: pricing, parameters and code examples

`product-recalls/eu-recalls` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Feu-recalls#inspect)

**Price:** $0.004188 per run in this example (actual price may vary) · **Modes:** sync

List safety alerts for non-food consumer products from the European Safety Gate system. Filter records by product category, notifying country, country of origin, risk type, or date range.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Feu-recalls#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Feu-recalls#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/eu-recalls"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/eu-recalls', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/eu-recalls", {});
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
	result, err := c.Run(ctx, "product-recalls/eu-recalls", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/eu-recalls` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date_to` | string |  | Only up to this date, YYYY-MM-DD.  |
| `keyword` | string |  | Search term, up to 100 characters, such as charger. On eu_recalls every word must match; on uk_recalls it can also be an ASIN or SKU. Required on search.  |
| `category` | string |  | Only one product category: a GOV.UK code such as toys on uk_recalls, the official English name such as Toys on eu_recalls.  |
| `date_from` | string |  | Only from this date on, YYYY-MM-DD.  |
| `risk_type` | string |  | Only one kind of risk, such as Chemical, Choking, Electric shock or Fire; upper or lower case.  |
| `page_token` | string |  | Pagination token: omit it for the first page, then pass back the next_page_token you received, unchanged and with the same other parameters. Each page is one call; the last page has no next_page_token.  |
| `risk_level` | string |  | Only one risk level: serious, high, medium or low on uk_recalls; Serious risk, Other risk levels or Other types of alerts on eu_recalls.  |
| `country_of_origin` | string |  | Only products made in this country, by English name, such as China, Germany or Türkiye; Unknown for those with no known origin. Get the names in use from eu_recall_stats with group_by set to country_of_origin.  |
| `notifying_country` | string |  | Only alerts notified by this country, by English name, such as Germany or France; upper or lower case.  |

## Details

This endpoint returns safety notifications for dangerous non-food products reported across the European Union. You can filter queries by keyword, classification, risk level, country, or alert dates. Each record provides product identification numbers, risk descriptions, regulatory actions, and image links.

### Use cases

- Monitor incoming safety alerts for designated product categories like toys or cosmetics.
- Check whether a specific brand, model, or barcode has an active safety notice in Europe.
- Track hazard patterns by manufacturing origin or notifying country over a custom time interval.
- Audit store inventory against reported chemical, choking, or electrical safety violations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/eu-recalls" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Only one product category: a GOV.UK code such as toys on uk_recalls, the official English name such as Toys on eu_recalls. |
| `country_of_origin` | string | No | Only products made in this country, by English name, such as China, Germany or Türkiye; Unknown for those with no known origin. Get the names in use from eu_recall_stats with group_by set to country_of_origin. |
| `date_from` | string | No | Only from this date on, YYYY-MM-DD. |
| `date_to` | string | No | Only up to this date, YYYY-MM-DD. |
| `keyword` | string | No | Search term, up to 100 characters, such as charger. On eu_recalls every word must match; on uk_recalls it can also be an ASIN or SKU. Required on search. |
| `notifying_country` | string | No | Only alerts notified by this country, by English name, such as Germany or France; upper or lower case. |
| `page_token` | string | No | Pagination token: omit it for the first page, then pass back the next_page_token you received, unchanged and with the same other parameters. Each page is one call; the last page has no next_page_token. |
| `risk_level` | string | No | Only one risk level: serious, high, medium or low on uk_recalls; Serious risk, Other risk levels or Other types of alerts on eu_recalls. |
| `risk_type` | string | No | Only one kind of risk, such as Chemical, Choking, Electric shock or Fire; upper or lower case. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_recalls",
  "count": 20,
  "next_page_token": "pt1.Iso5fxNigIhXOY652G6BNk3NMYpoU6JWZIoihj9t_6T1SSH7qodEOGuNRdhAf99NU1cT9gni0jn_Chx1njonLkD7HzG9EF7zFRTCuofhObuuD47wZ_pX6ooSKkL8gs34ABQ9vg8BzZXvRi9jQK2fmFBzh...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "product_recalls",
  "results": [
    {
      "alert_date": "2026-12-25",
      "alert_group": "Consumer",
      "alert_number": "OR/00138/26",
      "attribution": "European Commission Safety Gate (RAPEX) alerts via Opendatasoft public dataset healthref-europe-rapex-en (CC0 1.0 Universal).",
      "barcode": "2012000003132",
      "batch_number": "06072025",
      "category": "Toys",
      "collected_at": "2026-12-27T14:54:49+00:00",
      "counterfeit": "Unknown",
      "country_of_origin": "People's Republic of China",
      "description": "Black USB and battery operated (AA batteries) toy synthesiser with an attached microphone.",
      "image_url": "https://ec.europa.eu/safety-gate-alerts/public/api/notification/image/11250171",
      "legal_provision": "The product does not comply with the requirements of the Toy Safety Directive nor with the European standard EN 62115.",
      "license": "CC0-1.0",
      "measures": [
        "Measures ordered by economic operators (to: Distributor) Recall of the product from end users"
      ],
      "model": "202307, HL-3738SS",
      "modified_date": "2026-12-21",
      "notifying_country": "Slovenia",
      "oecd_category": "86000000 - Toys / Games",
      "other_countries": [],
      "platform": "product_recalls",
      "product_name": "Canto HL-3738SS Electronic Keyboard",
      "product_type": "Electronic keyboard",
      "rank": 1,
      "risk_description": "The toy's battery compartment opens easily without tools, making the batteries inside easily accessible to children. The construction of the battery compartm...",
      "risk_level": "Other risk levels",
      "risk_types": [
        "Burns"
      ],
      "source": "eu_safety_gate",
      "total_count": 32494,
      "url": "https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10120098"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].alert_number` | Official identification code assigned to the safety notification. |
| `results[].alert_date` | Calendar date when the alert was logged, formatted as YYYY-MM-DD. |
| `results[].product_name` | Commercial or brand name of the flagged item. |
| `results[].category` | Official product classification name, such as Toys or Cosmetics. |
| `results[].country_of_origin` | Country where the product was manufactured, or Unknown if unverified. |
| `results[].risk_level` | Severity category of the hazard, such as Serious risk or Other risk levels. |
| `results[].risk_types[]` | Specific physical or chemical dangers identified, such as Burns, Chemical, or Injuries. |
| `results[].measures[]` | Corrective actions ordered by distributors or public regulatory authorities. |
| `results[].image_url` | Direct link to a photograph of the reported product. |
| `next_page_token` | Pagination string to provide as page_token to fetch the subsequent batch of items. |

### Notes

- Dates must use the YYYY-MM-DD format for date_from and date_to.
- Queries return up to 20 items per call and allow access to a maximum of 2,000 records per search.
- Pass next_page_token into page_token with identical search parameters to view subsequent pages; the final page lacks this token.

### Pricing

$0.004188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/eu-recalls.json`](../../../catalog/models/product-recalls/eu-recalls.json) · Store page: https://www.sandbase.ai/model/product-recalls/eu-recalls
