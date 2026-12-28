# Product Recalls EU Alert Statistics API: pricing, parameters and code examples

`product-recalls/eu-recall-stats` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Feu-recall-stats#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List aggregate counts of European Union Safety Gate product safety alerts grouped by category, origin, country, or risk factors.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=100 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 100) * 1.0)) / 100.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Feu-recall-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Feu-recall-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/eu-recall-stats"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/eu-recall-stats', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/eu-recall-stats", {});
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
	result, err := c.Run(ctx, "product-recalls/eu-recall-stats", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/eu-recall-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. default `100`; range 1–100 |
| `group_by` | string |  | What to count by: category (default), notifying_country, country_of_origin, risk_level or risk_type.  |

## Details

This endpoint returns historical aggregate counts of EU Safety Gate alerts ranked by volume. Users can select aggregation fields such as category, notifying country, country of origin, risk level, or risk type. An optional limit parameter controls the number of ranked groups returned in the response.

### Use cases

- Compare product categories with the highest volume of consumer safety notices in the EU market.
- Identify the top notifying countries submitting safety gate alerts over time.
- Analyze the frequency of specific risk types across monitored consumer products.
- Track the primary originating countries for recalled goods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/eu-recall-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_by` | string | No | What to count by: category (default), notifying_country, country_of_origin, risk_level or risk_type. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 100). Billed per block of 100 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "eu_recall_stats",
  "count": 100,
  "platform": "product_recalls",
  "results": [
    {
      "alert_count": 6971,
      "attribution": "European Commission Safety Gate (RAPEX) alerts via Opendatasoft public dataset healthref-europe-rapex-en (CC0 1.0 Universal).",
      "collected_at": "2026-12-27T14:54:49+00:00",
      "group_by": "category",
      "group_count": 131,
      "group_key": "Toys",
      "license": "CC0-1.0",
      "platform": "product_recalls",
      "rank": 1,
      "source": "eu_safety_gate"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of aggregate rows returned in the current response. |
| `results[].alert_count` | Total number of alerts recorded for the specific group. |
| `results[].group_by` | Dimension used to aggregate the alert totals. |
| `results[].group_count` | Total number of distinct groups available for the chosen dimension. |
| `results[].group_key` | Name or identifier of the grouped category, country, or risk. |
| `results[].rank` | Ordinal position of the group sorted by alert count in descending order. |
| `results[].source` | Identifier of the system providing the alert records. |

### Notes

- Accepted values for group_by are category, notifying_country, country_of_origin, risk_level, and risk_type.
- The limit parameter accepts integer values between 1 and 100, defaulting to 100.
- Omitting the group_by parameter defaults the aggregation to product category.

### Pricing

$0.0045 per block of 100 rows: the default 100 rows cost $0.0045, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/eu-recall-stats.json`](../../../catalog/models/product-recalls/eu-recall-stats.json) · Store page: https://www.sandbase.ai/model/product-recalls/eu-recall-stats
