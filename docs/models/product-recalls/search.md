# Product Recalls US, UK and EU Search API: pricing, parameters and code examples

`product-recalls/search` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Fsearch#inspect)

**Price:** $0.004188 per run in this example (actual price may vary) · **Modes:** sync

Search consumer product safety recalls across the United States, United Kingdom, and European Union using keywords or product identifiers. Returns product titles, hazard descriptions, risk levels, and regulatory reference links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.004188 |
| limit=60 | 0.004188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004188 * Math.ceil(Math.min(60.0, Math.max(1.0, (params.limit ?? 60) * 1.0)) / 60.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/search", "keyword": "charger"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/search', {'keyword': 'charger'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/search", {
  "keyword": "charger"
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
	result, err := c.Run(ctx, "product-recalls/search", sandbase.Params{
		"keyword": "charger",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 60 (default 60). Billed per block of 60 rows. default `60`; range 1–60 |
| `keyword` | string | yes | Search term, up to 100 characters, such as charger. On eu_recalls every word must match; on uk_recalls it can also be an ASIN or SKU. Required on search.  |
| `date_from` | string |  | Only from this date on, YYYY-MM-DD.  |

## Details

This endpoint returns consumer safety recall records from official agencies across the US, UK, and EU. Requests require a search keyword and accept optional filters for minimum recall date and response size. Each result includes hazard details, item classifications, and links to the regulatory reports.

### Use cases

- Screen retail inventory items against international safety notices to prevent distributing unsafe goods.
- Monitor consumer electronics for reported shock and fire hazards across multiple jurisdictions.
- Verify used or refurbished products for active recall notices before listing them on resale platforms.
- Audit imported components by checking model numbers and product names against regulatory alert records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "charger"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search term, up to 100 characters, such as charger. On eu_recalls every word must match; on uk_recalls it can also be an ASIN or SKU. Required on search. |
| `date_from` | string | No | Only from this date on, YYYY-MM-DD. |
| `limit` | integer | No | Rows to return, 1 to 60 (default 60). Billed per block of 60 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 60,
  "platform": "product_recalls",
  "results": [
    {
      "attribution": "European Commission Safety Gate (RAPEX) alerts via Opendatasoft public dataset healthref-europe-rapex-en (CC0 1.0 Universal).",
      "brand_or_manufacturer": "IBHDME, TPSTER",
      "category": "Electrical appliances and equipment",
      "collected_at": "2026-12-27T14:54:49+00:00",
      "country_of_origin": "People's Republic of China",
      "hazard": "The product lacks adequate insulation between the primary and secondary circuits. The secondary USB ports and the connected cable can become live under mains...",
      "license": "CC0-1.0",
      "platform": "product_recalls",
      "rank": 1,
      "recall_date": "2026-12-25",
      "recall_number": "SR/03834/26",
      "region": "EU",
      "region_total_count": 1031,
      "risk_level": "Serious risk",
      "source": "eu_safety_gate",
      "title": "USB-TRAVELCHARGER",
      "url": "https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10120278"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of recall records returned in the response. |
| `results[].title` | Name or commercial description of the recalled item. |
| `results[].recall_number` | Official identification code assigned to the recall notice. |
| `results[].region` | Geographic jurisdiction of the issuing agency, such as US, UK, or EU. |
| `results[].hazard` | Description of the defect, safety hazard, or non-compliance issue. |
| `results[].recall_date` | Date the recall notice was issued in YYYY-MM-DD format. |
| `results[].risk_level` | Severity classification of the hazard assigned by the regulator. |
| `results[].brand_or_manufacturer` | Brand names or manufacturers associated with the recalled item. |
| `results[].url` | Web link to the official report on the agency website. |

### Notes

- The keyword parameter is required, accepts up to 100 characters, and can match product names, ASINs, or SKUs.
- The date_from parameter filters for records on or after the specified date in YYYY-MM-DD format.
- The limit parameter accepts an integer from 1 to 60, defaulting to 60.

### Pricing

$0.004188 per block of 60 rows: the default 60 rows cost $0.004188, up to 60 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/search.json`](../../../catalog/models/product-recalls/search.json) · Store page: https://www.sandbase.ai/model/product-recalls/search
