# Government Contracts Spending by State API: pricing, parameters and code examples

`gov-contracts/us-spending-by-state` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-state#inspect)

**Price:** $0.067188 per run in this example (actual price may vary) · **Modes:** sync

Get federal award totals, population counts, and per-capita spending figures across US states and territories.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.067188 |
| limit=60 | 0.067188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.067188 * Math.ceil(Math.min(60.0, Math.max(1.0, (params.limit ?? 60) * 1.0)) / 60.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-state#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-state#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-spending-by-state"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-spending-by-state', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-spending-by-state", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-spending-by-state", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-spending-by-state` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 60 (default 60). Billed per block of 60 rows. default `60`; range 1–60 |
| `keyword` | string |  | Search words such as software or cybersecurity, 3 to 100 characters. Optional.  |
| `end_date` | string |  | Last day, such as 2026-09-30. On its own it counts from 2007-10-01.  |
| `start_date` | string |  | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year.  |
| `award_category` | string |  | Kind of award: contracts (default), grants, loans or other for direct payments and the rest.  |
| `location_basis` | string |  | Which place decides the state: performance where the work is done (default) or recipient where the recipient is.  |

## Details

This endpoint returns aggregated federal award totals grouped by US state or territory, along with resident population and per-capita calculations. You can filter results by award category, specific keywords, custom date intervals, and location basis. When no dates are specified, totals cover the current federal fiscal year.

### Use cases

- Compare federal contracting dollars awarded across different states.
- Evaluate per-capita federal funding distribution for research or defense keywords.
- Contrast awards based on where work is performed versus where recipient organizations reside.
- Track year-over-year federal grant and loan totals by state.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-spending-by-state" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_category` | string | No | Kind of award: contracts (default), grants, loans or other for direct payments and the rest. |
| `end_date` | string | No | Last day, such as 2026-09-30. On its own it counts from 2007-10-01. |
| `keyword` | string | No | Search words such as software or cybersecurity, 3 to 100 characters. Optional. |
| `location_basis` | string | No | Which place decides the state: performance where the work is done (default) or recipient where the recipient is. |
| `start_date` | string | No | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year. |
| `limit` | integer | No | Rows to return, 1 to 60 (default 60). Billed per block of 60 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_spending_by_state",
  "count": 56,
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "award_amount": 143435324398.16,
      "collected_at": "2026-12-27T14:52:07+00:00",
      "currency": "USD",
      "license": "US-Public-Domain",
      "per_capita_amount": 16617.87,
      "period_end": "2026-12-31",
      "period_start": "2025-10-01",
      "platform": "gov_contracts",
      "population": 8631393,
      "rank": 1,
      "source": "usaspending",
      "state_code": "VA",
      "state_name": "Virginia"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of state and territory records returned. |
| `results[].state_code` | Two-letter postal abbreviation of the US state or territory. |
| `results[].state_name` | Full name of the US state or territory. |
| `results[].rank` | Position of the state ordered by total award amount. |
| `results[].award_amount` | Total aggregated federal funding amount in US dollars. |
| `results[].population` | Recorded population count for the state or territory. |
| `results[].per_capita_amount` | Average award funding per resident in US dollars. |
| `results[].period_start` | First date included in the spending aggregation. |
| `results[].period_end` | Last date included in the spending aggregation. |

### Notes

- Dates must follow the YYYY-MM-DD format and cannot precede 2007-10-01.
- The limit parameter accepts integer values from 1 to 60, defaulting to 60.
- Award category accepts contracts, grants, loans, or other.
- Location basis defaults to performance location but can be switched to recipient location.

### Pricing

$0.067188 per block of 60 rows: the default 60 rows cost $0.067188, up to 60 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-spending-by-state.json`](../../../catalog/models/gov-contracts/us-spending-by-state.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-spending-by-state
