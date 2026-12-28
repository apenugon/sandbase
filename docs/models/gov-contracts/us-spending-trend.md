# Government Contracts Spending Over Time API: pricing, parameters and code examples

`gov-contracts/us-spending-trend` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-trend#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

Get US federal spending totals aggregated by fiscal quarter, month, or fiscal year. Filter results by award category, date range, and keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-spending-trend"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-spending-trend', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-spending-trend", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-spending-trend", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-spending-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Search words such as software or cybersecurity, 3 to 100 characters. Optional.  |
| `end_date` | string |  | Last day, such as 2026-09-30. On its own it counts from 2007-10-01.  |
| `group_by` | string |  | Length of each row: quarter for fiscal quarters (default), month or fiscal_year.  |
| `start_date` | string |  | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year.  |
| `award_category` | string |  | Kind of award: contracts (default), idvs for framework agreements, grants, loans or other for direct payments and the rest.  |

## Details

This endpoint retrieves US federal award totals broken down into time buckets such as fiscal quarters, months, or fiscal years. Users can filter data using date boundaries, award classifications, and search terms. Omitting dates returns data for the active federal fiscal year starting on October 1.

### Use cases

- Track federal contract obligation trends across quarterly fiscal periods.
- Analyze annual grant and loan allocations matching specific technology keywords.
- Compare quarterly agency award volumes for cybersecurity initiatives over multi-year spans.
- Examine historical contract distribution shifts before setting corporate proposal strategies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-spending-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_category` | string | No | Kind of award: contracts (default), idvs for framework agreements, grants, loans or other for direct payments and the rest. |
| `end_date` | string | No | Last day, such as 2026-09-30. On its own it counts from 2007-10-01. |
| `group_by` | string | No | Length of each row: quarter for fiscal quarters (default), month or fiscal_year. |
| `keyword` | string | No | Search words such as software or cybersecurity, 3 to 100 characters. Optional. |
| `start_date` | string | No | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_spending_trend",
  "count": 5,
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "award_amount": 151598886504.1,
      "collected_at": "2026-12-27T14:52:07+00:00",
      "contract_obligations": 151598886504.1,
      "currency": "USD",
      "direct_obligations": 0,
      "fiscal_quarter": "1",
      "fiscal_year": "2026",
      "grant_obligations": 0,
      "idv_obligations": 0,
      "license": "US-Public-Domain",
      "loan_obligations": 0,
      "other_obligations": 0,
      "period_label": "FY2026-Q1",
      "platform": "gov_contracts",
      "rank": 1,
      "source": "usaspending"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of time periods included in the response. |
| `results[].period_label` | The human-readable label for the time bucket, such as the fiscal year and quarter. |
| `results[].award_amount` | The total dollar amount obligated for awards during this period. |
| `results[].contract_obligations` | The dollar value assigned specifically to contract obligations in this period. |
| `results[].currency` | The three-letter currency code for the reported award amounts, typically USD. |
| `results[].fiscal_quarter` | The federal fiscal quarter number corresponding to the reporting row. |
| `results[].fiscal_year` | The four-digit federal fiscal year of the reported period. |
| `results[].rank` | The sequential order index of the period row within the result set. |

### Notes

- Dates must follow the YYYY-MM-DD format and cannot precede 2007-10-01.
- Groupings accept quarter, month, or fiscal_year, defaulting to fiscal quarters.
- Omitting start and end dates limits the data retrieval to the current federal fiscal year.
- Setting the limit parameter restricts the maximum count of returned time periods.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-spending-trend.json`](../../../catalog/models/gov-contracts/us-spending-trend.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-spending-trend
