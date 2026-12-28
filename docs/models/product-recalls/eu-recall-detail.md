# Product Recalls EU Alert Details API: pricing, parameters and code examples

`product-recalls/eu-recall-detail` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Feu-recall-detail#inspect)

**Price:** $0.001917 per run in this example (actual price may vary) · **Modes:** sync

Get details for an individual EU Safety Gate product recall using its alert number. It returns product identifiers, risk assessments, notifying authorities, and required corrective actions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001917 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001917)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Feu-recall-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Feu-recall-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/eu-recall-detail", "alert_number": "SR/03704/26"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/eu-recall-detail', {'alert_number': 'SR/03704/26'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/eu-recall-detail", {
  "alert_number": "SR/03704/26"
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
	result, err := c.Run(ctx, "product-recalls/eu-recall-detail", sandbase.Params{
		"alert_number": "SR/03704/26",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/eu-recall-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `alert_number` | string | yes | Safety Gate alert number, such as SR/03704/26.  |

## Details

This endpoint retrieves full records for an EU Safety Gate safety alert. It accepts a specific alert number as the input parameter. The output contains hazard descriptions, legal violations, affected countries, and enforcement measures.

### Use cases

- Verify if a product inventory item is subject to an active EU safety recall.
- Audit chemical compliance and REACH regulation violations for imported merchandise.
- Display official hazard warnings and product photos inside retail compliance dashboards.
- Track market withdrawal actions ordered against specific online traders.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/eu-recall-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"alert_number": "SR/03704/26"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `alert_number` | string | Yes | Safety Gate alert number, such as SR/03704/26. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_recall_detail",
  "platform": "product_recalls",
  "results": {
    "alert_date": "2026-12-18",
    "alert_group": "Consumer",
    "alert_number": "SR/03704/26",
    "attribution": "European Commission Safety Gate (RAPEX) alerts via Opendatasoft public dataset healthref-europe-rapex-en (CC0 1.0 Universal).",
    "category": "Stationery",
    "collected_at": "2026-12-27T14:54:49+00:00",
    "counterfeit": "Unknown",
    "country_of_origin": "Unknown",
    "description": "Brown pencil case with several compartments and a transparent plastic window. Decorated with Capybara figures.",
    "image_url": "https://ec.europa.eu/safety-gate-alerts/public/api/notification/image/11249195",
    "legal_provision": "The product does not comply with the REACH Regulation.",
    "license": "CC0-1.0",
    "measures": [
      "Measures ordered by economic operators (to: Distributor) Withdrawal of the product from market"
    ],
    "modified_date": "2026-12-11",
    "notifying_country": "Norway",
    "oecd_category": "75000000 - Household / Office furniture / Furnishings",
    "online_trader": "Other(kidzly.no)",
    "other_countries": [],
    "platform": "product_recalls",
    "product_name": "Søt Kapibara Pennal",
    "product_type": "Pencil case",
    "risk_description": "The plastic material of the product has an excessive amount of bis(2-ethylhexyl) phthalate (DEHP) (measured value: 18.7 % by weight). DEHP may harm the healt...",
    "risk_level": "Serious risk",
    "risk_types": [
      "Chemical"
    ],
    "source": "eu_safety_gate",
    "url": "https://ec.europa.eu/safety-gate-alerts/screen/webReport/alertDetail/10119899"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.alert_number` | The official identification code for the safety alert. |
| `results.product_name` | The commercial name of the recalled merchandise. |
| `results.risk_level` | The assessed severity rating of the product hazard. |
| `results.risk_types[]` | Specific hazard categories, such as chemical or choking risks. |
| `results.legal_provision` | The regulation or legal standard violated by the item. |
| `results.measures[]` | Enforcement actions or commercial restrictions ordered for the product. |
| `results.notifying_country` | The European country that submitted the safety notification. |
| `results.image_url` | Direct link to the official product photograph. |

### Notes

- The alert_number parameter must match the EU Safety Gate format, such as SR/03704/26.
- Queries with an unrecognized alert number return an empty result.
- The response contains CC0 1.0 attribution metadata alongside the alert details.

### Pricing

$0.001917 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/eu-recall-detail.json`](../../../catalog/models/product-recalls/eu-recall-detail.json) · Store page: https://www.sandbase.ai/model/product-recalls/eu-recall-detail
