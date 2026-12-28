# Product Recalls Database Totals API: pricing, parameters and code examples

`product-recalls/recall-totals` · data API · Product Recalls · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-recalls.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-recalls%2Frecall-totals#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Get total notice counts, recent recall numbers, and latest record dates across US, UK, and EU safety databases without providing any inputs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Frecall-totals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-recalls%2Frecall-totals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-recalls/recall-totals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-recalls/recall-totals', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-recalls/recall-totals", {});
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
	result, err := c.Run(ctx, "product-recalls/recall-totals", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-recalls/recall-totals` with the body above minus `model`.

## Details

This endpoint returns summary statistics across the US CPSC, UK OPSS, and EU Safety Gate registers. It reports total archived notices for the UK and EU, the count of US recalls issued over the last 90 days, and the date of the latest entry in each system. No query parameters or request body fields are required.

### Use cases

- Monitor the freshness and newest entry dates across regional product safety registers.
- Display aggregate recall volumes across the US, UK, and European Union on a compliance dashboard.
- Check whether local recall datasets match the latest authority totals.
- Track rolling 90-day recall volume trends from the US Consumer Product Safety Commission.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-recalls/recall-totals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recall_totals",
  "platform": "product_recalls",
  "results": {
    "as_of": "2026-12-27T14:54:55+00:00",
    "attribution": "US CPSC SaferProducts (Public Domain); UK OPSS / GOV.UK (OGL-UK-3.0); European Commission Safety Gate via Opendatasoft (CC0 1.0).",
    "eu_safety_gate": {
      "latest_date": "2026-12-25",
      "total_count": 32494
    },
    "license": "Public-Domain / OGL-UK-3.0 / CC0-1.0",
    "platform": "product_recalls",
    "source": "us_cpsc,uk_opss,eu_safety_gate",
    "uk_opss": {
      "latest_date": "2026-12-24",
      "total_count": 3929
    },
    "us_cpsc": {
      "latest_date": "2026-12-17",
      "recent_90d_count": 117
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.as_of` | ISO 8601 timestamp indicating when the summary metrics were gathered. |
| `results.attribution` | Required source credit and licensing terms for referencing the data. |
| `results.eu_safety_gate.latest_date` | Date of the most recent notice recorded in the EU Safety Gate register. |
| `results.eu_safety_gate.total_count` | Total count of all notices stored in the EU Safety Gate database. |
| `results.uk_opss.latest_date` | Date of the most recent notice recorded in the UK OPSS database. |
| `results.uk_opss.total_count` | Total count of all notices stored in the UK OPSS database. |
| `results.us_cpsc.latest_date` | Date of the most recent recall issued by the US CPSC. |
| `results.us_cpsc.recent_90d_count` | Number of US CPSC recalls issued within the last 90 days. |

### Notes

- No request parameters or body values are accepted.
- US CPSC metrics reflect a rolling 90-day count rather than an all-time historical total.
- Dates follow the ISO 8601 YYYY-MM-DD standard.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-recalls/recall-totals.json`](../../../catalog/models/product-recalls/recall-totals.json) · Store page: https://www.sandbase.ai/model/product-recalls/recall-totals
