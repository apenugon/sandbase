# Fiscal.ai Metrics Ratios List API: pricing, parameters and code examples

`fiscal-ai/metrics-ratios-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fiscal-ai.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fiscal-ai%2Fmetrics-ratios-list#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Call to find a ratio id before requesting a series, and to check `hasDailyData` before asking for a daily one - not every ratio has it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fiscal-ai%2Fmetrics-ratios-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fiscal-ai%2Fmetrics-ratios-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/metrics-ratios-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/metrics-ratios-list', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fiscal-ai/metrics-ratios-list", {});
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
	result, err := c.Run(ctx, "fiscal-ai/metrics-ratios-list", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fiscal-ai/metrics-ratios-list` with the body above minus `model`.

## Details

This API returns a master directory of available financial metrics and ratios alongside their metadata and calculation formulas. It requires no request parameters or request body. Use it to discover valid ratio identifiers and verify whether daily historical data is supported before requesting time-series values.

### Use cases

- Discover valid ratio identifiers to use when requesting periodic metric series.
- Verify if a metric supports daily frequency before querying daily ratio endpoints.
- Populate metric selection menus and category filters in financial analysis tools.
- Retrieve formatting rules and human-readable formulas to display alongside calculated metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/metrics-ratios-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "category": "Valuation",
    "formulaHuman": "Stock Price",
    "hasDailyData": true,
    "isCurrency": true,
    "metricFormat": "ratio",
    "metricName": "Stock Price",
    "ratioId": "market_data_share_price"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].category` | The high-level classification grouping for the metric, such as Valuation. |
| `[].formulaHuman` | A plain-text description or calculation formula explaining how the metric is derived. |
| `[].hasDailyData` | A boolean indicating whether daily time-series data is available for this metric. |
| `[].isCurrency` | A boolean flag indicating whether the metric value represents a monetary currency amount. |
| `[].metricFormat` | The display format type for the metric, such as 'ratio' or 'number'. |
| `[].metricName` | The human-readable label or title of the metric. |
| `[].ratioId` | The unique machine-readable string identifier used to request this metric in series endpoints. |

### Notes

- This endpoint takes no request parameters and returns all metrics in a single JSON array without pagination.
- Verify that `hasDailyData` is true before requesting metric records from [fiscal-ai/ratios-daily](/apis/fiscal-ai/ratios-daily).
- Use the values found in `ratioId` to query historical interval metrics in [fiscal-ai/ratios-series](/apis/fiscal-ai/ratios-series).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/metrics-ratios-list.json`](../../../catalog/models/fiscal-ai/metrics-ratios-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/metrics-ratios-list
