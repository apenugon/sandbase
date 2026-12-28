# US Regulations Federal Register Document Trends API: pricing, parameters and code examples

`us-regulations/publication-trend` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fpublication-trend#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get counts of Federal Register documents grouped by day or month across a specified date range. Filter results by specific keywords to inspect regulatory volume over time.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=365 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(365.0, Math.max(1.0, (params.limit ?? 365) * 1.0)) / 365.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fpublication-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fpublication-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/publication-trend"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/publication-trend', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/publication-trend", {});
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
	result, err := c.Run(ctx, "us-regulations/publication-trend", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/publication-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 365 (default 365). Billed per block of 365 rows. default `365`; range 1–365 |
| `since` | string |  | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on.  |
| `until` | string |  | Only up to this date, YYYY-MM-DD.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `interval` | string |  | Length of each period: monthly (the default) or daily.  |

## Details

This endpoint returns historical Federal Register document volumes aggregated into daily or monthly intervals, ordered newest first. Callers can supply keyword queries and date boundaries to target specific topics or agencies. Up to 365 interval periods return in a single response.

### Use cases

- Track monthly fluctuations in environmental rulemaking documents.
- Measure daily regulatory spikes following major executive orders or policy shifts.
- Analyze historical document activity levels for specific federal agencies over several years.
- Forecast compliance team workloads by detecting seasonal shifts in federal document volume.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/publication-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `interval` | string | No | Length of each period: monthly (the default) or daily. |
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `since` | string | No | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on. |
| `until` | string | No | Only up to this date, YYYY-MM-DD. |
| `limit` | integer | No | Rows to return, 1 to 365 (default 365). Billed per block of 365 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publication_trend",
  "count": 365,
  "platform": "us_regulations",
  "results": [
    {
      "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
      "document_count": 1972,
      "interval": "monthly",
      "license": "US-Public-Domain",
      "period": "2026-12-01",
      "platform": "us_regulations",
      "rank": 1,
      "source": "federal_register",
      "total_count": 1015744
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of interval entries returned in the response. |
| `results[].period` | Start date of the interval period in YYYY-MM-DD format. |
| `results[].interval` | Time grouping applied to the count, such as monthly or daily. |
| `results[].document_count` | Number of matching documents released during the period. |
| `results[].total_count` | Cumulative document count across all recorded periods. |
| `results[].rank` | Sequential position of the interval record, ordered newest first. |
| `results[].source` | Registry identifier for the returned document set. |

### Notes

- Dates for 'since' and 'until' require the YYYY-MM-DD format.
- The 'limit' parameter accepts values from 1 to 365, defaulting to 365.
- The 'interval' parameter defaults to 'monthly' if omitted.
- The 'keyword' parameter accepts search text up to 100 characters.

### Pricing

$0.045 per block of 365 rows: the default 365 rows cost $0.045, up to 365 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/publication-trend.json`](../../../catalog/models/us-regulations/publication-trend.json) · Store page: https://www.sandbase.ai/model/us-regulations/publication-trend
