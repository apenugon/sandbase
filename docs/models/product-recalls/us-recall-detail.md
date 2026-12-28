# Product Recalls US Recall Details API: pricing, parameters and code examples

`product-recalls/us-recall-detail` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Fus-recall-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed information about a United States Consumer Product Safety Commission recall using a recall number or recall ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fus-recall-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Fus-recall-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/us-recall-detail", "recall_number": "27137"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/us-recall-detail', {'recall_number': '27137'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/us-recall-detail", {
  "recall_number": "27137"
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
	result, err := c.Run(ctx, "product-recalls/us-recall-detail", sandbase.Params{
		"recall_number": "27137",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/us-recall-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `recall_id` | string |  | ID of the recall record, such as 11101, from us_recalls. Pass it or recall_number.  |
| `recall_number` | string |  | CPSC recall number of five digits, such as 27137; 27-137 works too. Pass it or recall_id; if both are given, this one is used.  |

## Details

This endpoint returns complete records for a specific United States Consumer Product Safety Commission recall, including affected products, hazard descriptions, injury reports, remedies, and product photos. Requests require either a five-digit recall number or an internal recall identifier. If both parameters are supplied, the recall number takes precedence.

### Use cases

- Check whether an inventory item matches a safety alert by looking up its recall number.
- Display official hazard summaries and remedy instructions on consumer protection dashboards.
- Extract image links and product descriptions to verify recalled items in e-commerce listings.
- Track reported incident counts and affected unit counts for product safety compliance audits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/us-recall-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"recall_number": "27137"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `recall_id` | string | No | ID of the recall record, such as 11101, from us_recalls. Pass it or recall_number. |
| `recall_number` | string | No | CPSC recall number of five digits, such as 27137; 27-137 works too. Pass it or recall_id; if both are given, this one is used. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_recall_detail",
  "platform": "product_recalls",
  "results": {
    "attribution": "US Consumer Product Safety Commission (CPSC) SaferProducts Recall API (https://www.saferproducts.gov). Public Domain.",
    "collected_at": "2026-12-27T14:54:41+00:00",
    "description": "This recall involves Vuly Play’s home playground equipment: the Vuly Max 2.1 swing sets and the Quest 2.1 monkey bar playsets. Only the sets’ swing seat, sol...",
    "hazards": [
      "The swing’s seats in the playground equipment can detach, posing a risk of serious injury from fall hazard."
    ],
    "image_urls": [
      "https://www.cpsc.gov/s3fs-public/American1.gif"
    ],
    "injuries": [
      "American Play has received 381 reports worldwide, including 230 in the United States, of the swing’s seat detaching from the playground. The incidents result..."
    ],
    "last_published_date": "2026-12-17",
    "license": "Public-Domain",
    "manufacturer_countries": [
      "China"
    ],
    "manufacturers": [],
    "platform": "product_recalls",
    "products": [
      "Vuly Play Max 2.1 Swing Sets and Quest 2.1 Monkey Bar Playsets"
    ],
    "recall_date": "2026-12-17",
    "recall_id": "11101",
    "recall_number": "27137",
    "remedies": [
      "Consumers should stop using the swing’s seats immediately and contact Vuly Play for a free replacement swing seat, including shipping and swing removal instr..."
    ],
    "remedy_options": [
      "Replace"
    ],
    "retailers": [
      "Sold Online At:\nVulyplay.com from October 2025 through September 2026 for between $30 and $59 for the individual swing and for between $1,050 and $4,000 for ..."
    ],
    "source": "us_cpsc",
    "title": "American Play Recalls Vuly Play Children’s Playground Equipment Due to Risk of Serious Injury from Fall Hazard",
    "units_affected": [
      "About 9,236 (In addition, about 1,278 were sold in Canada)"
    ],
    "upcs": [],
    "url": "https://www.cpsc.gov/Recalls/2027/American-Play-Recalls-Vuly-Play-Childrens-Playground-Equipment-Due-to-Risk-of-Serious-Injury-from-Fall-Hazard"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.recall_number` | Five-digit identifier assigned to the recall. |
| `results.title` | Official headline of the recall announcement. |
| `results.hazards[]` | Specific risk or danger posed by the affected product. |
| `results.products[]` | Names and models of the recalled products. |
| `results.units_affected[]` | Estimated quantity of affected items distributed or sold. |
| `results.injuries[]` | Reported incidents, injuries, or property damage linked to the product. |
| `results.remedies[]` | Actions consumers should take, such as replacements or repairs. |
| `results.image_urls[]` | Direct links to official product photographs. |

### Notes

- Provide either recall_number or recall_id; if both are present, recall_number is used.
- Recall numbers accept formats with or without hyphens, such as 27137 or 27-137.
- Supplying an unrecognized recall number or identifier returns an empty result set.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/us-recall-detail.json`](../../../catalog/models/product-recalls/us-recall-detail.json) · Store page: https://www.sandbase.ai/model/product-recalls/us-recall-detail
