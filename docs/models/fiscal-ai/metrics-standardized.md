# Fiscal.ai Metrics Standardized API: pricing, parameters and code examples

`fiscal-ai/metrics-standardized` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fiscal-ai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fiscal-ai%2Fmetrics-standardized#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Call to find the standardized metric id for a concept before requesting statements, rather than guessing at a name.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fiscal-ai%2Fmetrics-standardized#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fiscal-ai%2Fmetrics-standardized#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/metrics-standardized"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/metrics-standardized', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fiscal-ai/metrics-standardized", {});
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
	result, err := c.Run(ctx, "fiscal-ai/metrics-standardized", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fiscal-ai/metrics-standardized` with the body above minus `model`.

## Details

This endpoint returns the complete catalog of standardized financial metrics available across all reporting templates. It requires no request parameters or company identifiers, providing a reference list to look up metric IDs before querying financial statements.

### Use cases

- Look up valid standardized metric IDs before requesting standardized income statements or balance sheets.
- Determine which reporting templates support a specific metric such as Gross Profit or Total Revenues.
- Check metric metadata to confirm whether a data point represents currency or a point-in-time snapshot.
- Build internal data mappings between standardized financial concepts and proprietary reporting schemas.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/metrics-standardized" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "metrics": [
    {
      "headers": [],
      "isCurrency": true,
      "isPointInTime": false,
      "metricFormat": "number",
      "metricName": "Total Revenues",
      "reportingTemplates": [
        "Standard"
      ],
      "standardizedMetricId": "income_statement_total_revenues",
      "statementType": "Income Statement"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `metrics[]` | List of available standardized financial metric definitions. |
| `metrics[].headers` | Array of parent headers or groupings under which the metric appears in financial statement layouts. |
| `metrics[].isCurrency` | Boolean indicating whether the metric value is denominated in a currency. |
| `metrics[].isPointInTime` | Boolean indicating whether the metric represents a specific point in time rather than a period of time. |
| `metrics[].metricFormat` | The data format of the metric, such as 'number'. |
| `metrics[].metricName` | The human-readable display name of the metric. |
| `metrics[].reportingTemplates[]` | The industry reporting templates that include this metric, such as Standard, Capital Markets, Insurance, or Utilities. |
| `metrics[].standardizedMetricId` | The unique snake_case identifier used to query this metric in financial statement endpoints. |
| `metrics[].statementType` | The financial statement where the metric appears, such as 'Income Statement'. |

### Notes

- The endpoint takes an empty JSON object as its request body and requires no query parameters or company identifiers.
- Use the returned `standardizedMetricId` values when querying endpoints like [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) and [fiscal-ai/financials-balance-sheet](/apis/fiscal-ai/financials-balance-sheet).
- To view standardized metrics filtered or grouped by specific industry templates, refer to [fiscal-ai/metrics-standardized-by-template](/apis/fiscal-ai/metrics-standardized-by-template).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/metrics-standardized.json`](../../../catalog/models/fiscal-ai/metrics-standardized.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/metrics-standardized
