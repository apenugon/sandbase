# Government Contracts US Agency Budgets API: pricing, parameters and code examples

`gov-contracts/us-agencies` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-agencies#inspect)

**Price:** $0.003 per run in this example (actual price may vary) · **Modes:** sync

List top-level United States federal agencies with their current fiscal year budget authority, obligations, and outlays. Filter by agency name or sort by financial metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-agencies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-agencies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-agencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-agencies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-agencies", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-agencies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-agencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort by budget_authority_amount (default), obligated_amount, outlay_amount, budget_share_pct or agency_name.  |
| `order` | string |  | desc for largest or latest first (default), or asc.  |
| `keyword` | string |  | Part of an agency name or abbreviation, such as Defense or NASA. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns current fiscal year budget and spending data for 111 top-level US federal agencies in United States dollars. Users can filter results by agency keyword or sort agencies by budget authority, obligated amount, outlays, or budget share. Results return 20 agencies per page using token-based pagination.

### Use cases

- Rank federal agencies by annual budget authority to identify top spending bodies.
- Track obligated versus outlayed amounts to monitor agency fund utilization.
- Find specific agency codes and profile links for research on government programs.
- Calculate federal budget share allocations across cabinet departments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-agencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Part of an agency name or abbreviation, such as Defense or NASA. Optional. |
| `order` | string | No | desc for largest or latest first (default), or asc. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Sort by budget_authority_amount (default), obligated_amount, outlay_amount, budget_share_pct or agency_name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_agencies",
  "count": 20,
  "next_page_token": "pt1.YI6gfcXDzRVDbIogRdB1dorqMLsaz10f4ThhbVVvOyGieSR4_Q2WLFgODuuM-J2DuCssmhTu9p_01wEYIaTvYDhMylzqQJJgOMCGZecU8TpBwT276ywOwME8TSoPI-9u4yp2DvJyB_LJzi8aHLdvWZiNu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "agency_code": "HHS",
      "agency_id": "806",
      "agency_name": "Department of Health and Human Services",
      "agency_slug": "department-of-health-and-human-services",
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "budget_authority_amount": 3524332883053.65,
      "budget_share_pct": 25,
      "collected_at": "2026-12-27T14:51:56+00:00",
      "currency": "USD",
      "fiscal_quarter": "4",
      "fiscal_year": "2026",
      "license": "US-Public-Domain",
      "obligated_amount": 3178504574728.37,
      "outlay_amount": 2954915382244.14,
      "platform": "gov_contracts",
      "rank": 1,
      "source": "usaspending",
      "toptier_code": "075",
      "total_count": 111,
      "url": "https://www.usaspending.gov/agency/department-of-health-and-human-services"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of agency records returned in the current page. |
| `next_page_token` | Pagination string to provide in the subsequent request to fetch the next set of agencies. |
| `results[].agency_name` | Full official name of the federal agency. |
| `results[].agency_code` | Short abbreviation or acronym representing the agency. |
| `results[].budget_authority_amount` | Total authorized funding amount allocated to the agency for the fiscal year in USD. |
| `results[].budget_share_pct` | Percentage of the total federal budget represented by the agency's budget authority. |
| `results[].obligated_amount` | Cumulative dollar amount the agency has legally committed to spend. |
| `results[].outlay_amount` | Actual dollar amount disbursed by the agency. |
| `results[].rank` | Relative ranking position of the agency based on the selected sort criteria. |
| `results[].fiscal_year` | The reporting fiscal year for the displayed financial metrics. |

### Notes

- Results return 20 agencies per page; pass next_page_token into page_token to retrieve following pages.
- The last page of results omits the next_page_token field.
- Sorting defaults to descending by budget_authority_amount, but can be configured by obligated_amount, outlay_amount, budget_share_pct, or agency_name.

### Pricing

$0.003 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-agencies.json`](../../../catalog/models/gov-contracts/us-agencies.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-agencies
