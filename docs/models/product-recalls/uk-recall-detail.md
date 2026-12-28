# Product Recalls UK Notice Details API: pricing, parameters and code examples

`product-recalls/uk-recall-detail` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Fuk-recall-detail#inspect)

**Price:** $0.001917 per run in this example (actual price may vary) · **Modes:** sync

Look up detailed safety recall records for a specific UK product notice using its official report link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001917 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001917)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fuk-recall-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fuk-recall-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/uk-recall-detail", "url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/uk-recall-detail', {'url': 'https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/uk-recall-detail", {
  "url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074"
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
	result, err := c.Run(ctx, "product-recalls/uk-recall-detail", sandbase.Params{
		"url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/uk-recall-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Link of the UK notice, such as https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-vevor-mig-welder-2109-0358; take it from url on uk_recalls.  |

## Details

This endpoint retrieves product safety notice records from the UK Office for Product Safety and Standards. It requires the URL of a specific UK product recall notice. Results include hazard classifications, product identifiers such as ASIN or SKU, corrective actions, and attached report files.

### Use cases

- Extract product identifiers like ASIN and SKU to cross-reference inventory against safety alerts.
- Retrieve hazard descriptions and risk levels to audit imported goods for regulatory compliance.
- Access official notice PDF attachments for compliance recordkeeping.
- Review government enforcement actions taken against non-compliant consumer items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/uk-recall-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Link of the UK notice, such as https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-vevor-mig-welder-2109-0358; take it from url on uk_recalls. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "uk_recall_detail",
  "platform": "product_recalls",
  "results": {
    "alert_date": "2026-12-22",
    "alert_number": "2612-0074",
    "amazon_identifiers": "FBA15MCVX02ZU000003, X001XIEWVT",
    "asin": "B0CQXGHK2V",
    "attachments": [
      {
        "content_type": "application/pdf",
        "title": "Link to product image and PDF",
        "url": "https://assets.publishing.service.gov.uk/media/6b2a5df8cca583e1904cd365/2612-0074-product-safety-report-smart-USB-charging-station.pdf"
      }
    ],
    "attribution": "UK Office for Product Safety and Standards via GOV.UK Content/Search API (https://www.gov.uk/product-safety-alerts-reports-recalls). Contains public sector i...",
    "category": "electrical-appliances-equipment",
    "corrective_action": "The import has been rejected at the border. The listing has been removed by the online marketplace (Amazon).",
    "country_of_origin": "China",
    "description": "Product Safety Report for Smart i13 USB Charging Station presenting a risk of electric shock.",
    "hazard": "The product presents a high risk of electric shock because the insulation between the mains input and USB output circuits was found to be inadequate.",
    "license": "OGL-UK-3.0",
    "manufacturer": "Shenzhen Ruifeng Microelectronics Co. Ltd",
    "measures": [
      "import-rejected-at-border"
    ],
    "model": "i13",
    "platform": "product_recalls",
    "product_details": [
      {
        "name": "Type",
        "value": "Electrical appliances and equipment - Chargers"
      }
    ],
    "product_name": "Smart i13 USB Charging Station sold via Amazon",
    "product_type": "Electrical appliances and equipment - Chargers",
    "risk_level": "high",
    "sku": "1W-UJ5R-URM8",
    "source": "uk_opss",
    "title": "Product Safety Report: Smart i13 USB Charging Station sold via Amazon (2612-0074)",
    "updated_at": "2026-12-22T11:26:42+00:00",
    "url": "https://www.gov.uk/product-safety-alerts-reports-recalls/product-safety-report-smart-i13-usb-charging-station-sold-via-amazon-2612-0074"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.alert_number` | The official identifier assigned to the product safety alert. |
| `results.asin` | The Amazon Standard Identification Number associated with the product. |
| `results.hazard` | A description of the defect or danger identified in the product. |
| `results.risk_level` | The assessed severity rating of the hazard, such as high. |
| `results.corrective_action` | The regulatory or vendor measures enforced regarding the product. |
| `results.country_of_origin` | The manufacturing country of the flagged product. |
| `results.attachments[].url` | The direct web address to an attached report document or image. |
| `results.product_details[].name` | The category or attribute label listed in the product specifications. |

### Notes

- The url parameter requires a full GOV.UK product safety alert web address.
- An invalid or non-existent URL returns an empty result object.
- The response only contains product identifiers that are explicitly stated in the source notice.

### Pricing

$0.001917 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/uk-recall-detail.json`](../../../catalog/models/product-recalls/uk-recall-detail.json) · Store page: https://www.sandbase.ai/model/product-recalls/uk-recall-detail
