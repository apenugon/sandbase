# Government Contracts Spending by Agency API: pricing, parameters and code examples

`gov-contracts/us-spending-by-agency` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-agency#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List federal award totals aggregated by awarding agency across optional date ranges, categories, and keyword filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-agency#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-agency#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-spending-by-agency"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-spending-by-agency', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-spending-by-agency", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-spending-by-agency", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-spending-by-agency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search words such as software or cybersecurity, 3 to 100 characters. Optional.  |
| `end_date` | string |  | Last day, such as 2026-09-30. On its own it counts from 2007-10-01.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year.  |
| `award_category` | string |  | Kind of award: contracts (default), idvs for framework agreements, grants, loans or other for direct payments and the rest.  |

## Details

This endpoint returns total federal award amounts ranked by awarding agency, displaying 20 agencies per page. Users can filter results by award category, keyword, and date intervals. If dates are omitted, the totals cover the current federal fiscal year.

### Use cases

- Track which federal agencies award the most funding for cybersecurity initiatives.
- Analyze annual contract distribution patterns across major defense and civil departments.
- Compare federal grant allocations between different departments over custom date ranges.
- Identify primary government departments issuing loan and framework agreements in specific sectors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-spending-by-agency" \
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
| `keyword` | string | No | Search words such as software or cybersecurity, 3 to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_spending_by_agency",
  "count": 20,
  "next_page_token": "pt1.UwdCP63Jt-kIqcAGvQRWS19nB_v8mZJpkGxHoOr69mYaFQ_1ezeX7alA6Pben-Uw4DzDitRf1EJDmsG35jof6meANf9Vy6AADETBSubUX08VGdhGw3Aetr46jFzRRVzQRfveWHp4ZIaQTVTAQbk3LAZg_...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "agency_code": "DOD",
      "agency_id": "1173",
      "agency_name": "Department of Defense",
      "agency_slug": "department-of-defense",
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "award_amount": 531825062246.24,
      "collected_at": "2026-12-27T14:52:00+00:00",
      "currency": "USD",
      "license": "US-Public-Domain",
      "period_end": "2026-12-31",
      "period_start": "2025-10-01",
      "platform": "gov_contracts",
      "rank": 1,
      "source": "usaspending",
      "url": "https://www.usaspending.gov/agency/department-of-defense"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].agency_name` | Official name of the federal department or agency. |
| `results[].agency_code` | Short code or abbreviation identifying the agency. |
| `results[].rank` | Ranking position of the agency based on total award amounts. |
| `results[].award_amount` | Summed dollar value of awards issued by the agency during the period. |
| `results[].currency` | Three-letter currency code for the aggregated amount. |
| `results[].period_start` | First day of the time interval included in the calculation. |
| `results[].period_end` | Last day of the time interval included in the calculation. |
| `next_page_token` | Pagination token used to fetch the subsequent page of agency totals. |

### Notes

- Each response returns up to 20 records; supply next_page_token as page_token to view the next page.
- Dates require YYYY-MM-DD format and cannot precede 2007-10-01.
- Omitting both start_date and end_date defaults the query to the active federal fiscal year.
- The keyword parameter accepts search strings from 3 to 100 characters.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-spending-by-agency.json`](../../../catalog/models/gov-contracts/us-spending-by-agency.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-spending-by-agency
