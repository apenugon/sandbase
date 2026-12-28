# Product Recalls Identifier Lookup API: pricing, parameters and code examples

`product-recalls/identifier-search` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Fidentifier-search#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up US, UK, and EU product safety recalls using an Amazon ASIN, UPC, EAN barcode, SKU, or model number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fidentifier-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fidentifier-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/identifier-search", "identifier": "B0CQXGHK2V"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/identifier-search', {'identifier': 'B0CQXGHK2V'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/identifier-search", {
  "identifier": "B0CQXGHK2V"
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
	result, err := c.Run(ctx, "product-recalls/identifier-search", sandbase.Params{
		"identifier": "B0CQXGHK2V",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/identifier-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `identifier` | string | yes | Product identifier of 3 to 60 characters: Amazon ASIN, SKU, UPC, EAN barcode, batch or model number, such as B0CQXGHK2V.  |

## Details

This endpoint returns official product safety recall records matching a specific product identifier from regulatory databases in the US, UK, and EU. It requires a string identifier such as an ASIN, barcode, or model number, with an optional limit parameter to cap the total output count. The results provide recall dates, hazard details, reference numbers, and links to the original notices.

### Use cases

- Screen an inventory of Amazon ASINs against public recall databases before listing items for sale.
- Flag potentially recalled warehouse inventory by scanning EAN or UPC barcodes at intake.
- Check customer support product claims against historical safety notices using manufacturer model numbers.
- Alert compliance teams when a catalog item matches an open safety alert in US, UK, or EU jurisdictions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/identifier-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"identifier": "B0CQXGHK2V"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `identifier` | string | Yes | Product identifier of 3 to 60 characters: Amazon ASIN, SKU, UPC, EAN barcode, batch or model number, such as B0CQXGHK2V. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "identifier_search",
  "count": 1,
  "platform": "product_recalls",
  "results": [
    {
      "attribution": "UK Office for Product Safety and Standards via GOV.UK Content/Search API (https://www.gov.uk/product-safety-alerts-reports-recalls). Contains public sector i...",
      "collected_at": "2026-12-27T14:54:51+00:00",
      "hazard": "Product Safety Report for Smart i13 USB Charging Station presenting a risk of electric shock.",
      "license": "OGL-UK-3.0",
      "platform": "product_recalls",
      "rank": 1,
      "recall_date": "2026-12-22",
      "recall_number": "2612-0074",
      "region": "UK",
      "source": "uk_opss",
      "title": "Product Safety Report: Smart i13 USB Charging Station sold via Amazon (2612-0074)",
      "url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the operation executed by the API. |
| `count` | The total number of recall notices returned in the results array. |
| `results[].attribution` | Legal attribution text acknowledging the regulatory body that released the notice. |
| `results[].hazard` | A summary of the safety risk or defect identified in the product. |
| `results[].license` | The open data license applicable to the recall notice. |
| `results[].recall_date` | The date when the regulator issued the recall notice in YYYY-MM-DD format. |
| `results[].recall_number` | The official identifier or case number assigned to the notice by the regulatory authority. |
| `results[].region` | The geographic jurisdiction where the notice was issued, such as UK, US, or EU. |
| `results[].title` | The official headline or title of the product safety notice. |
| `results[].url` | The direct web link to the official government recall notice. |

### Notes

- The identifier parameter accepts a string between 3 and 60 characters, including ASINs, SKUs, UPCs, EANs, and model numbers.
- Matches rely on text search, so codes containing slashes or hyphens may return similar partial matches that require verification against the original notice.
- An empty result list indicates no text match was found, not that a product is certified safe or free of recalls.
- The optional limit parameter restricts the response length to at most the specified number of records.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/identifier-search.json`](../../../catalog/models/product-recalls/identifier-search.json) · Store page: https://www.sandbase.ai/model/product-recalls/identifier-search
