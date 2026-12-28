# Government Contracts Spending by Industry API: pricing, parameters and code examples

`gov-contracts/us-spending-by-industry` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-industry#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List total United States federal contract spending aggregated by NAICS industry code. Filter results by award category, date range, or keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-industry#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-industry#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-spending-by-industry"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-spending-by-industry', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-spending-by-industry", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-spending-by-industry", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-spending-by-industry` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search words such as software or cybersecurity, 3 to 100 characters. Optional.  |
| `end_date` | string |  | Last day, such as 2026-09-30. On its own it counts from 2007-10-01.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year.  |
| `award_category` | string |  | Kind of award: contracts (default) or idvs for framework agreements.  |

## Details

This endpoint returns United States federal contract award totals grouped by NAICS industry classifications, ordered by spending rank. Calls without date parameters return data for the current federal fiscal year. Optional inputs include start and end dates, keyword filters, and award categories such as standard contracts or framework agreements.

### Use cases

- Compare total federal funding allocations across different commercial sectors.
- Identify top-ranked NAICS industry categories receiving government awards in a given fiscal year.
- Filter federal industry spending by keywords such as cybersecurity or healthcare.
- Track historical federal procurement volumes across industries between 2007 and present dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-spending-by-industry" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_category` | string | No | Kind of award: contracts (default) or idvs for framework agreements. |
| `end_date` | string | No | Last day, such as 2026-09-30. On its own it counts from 2007-10-01. |
| `keyword` | string | No | Search words such as software or cybersecurity, 3 to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_spending_by_industry",
  "count": 20,
  "next_page_token": "pt1.YG3-wc46PAHQi_8FdpK9KPqRkf21O6YLwUSFGLyR5npuJrld_fvWf7EMPQNAYcvOD5wDPymOR1-o7lwfeoszBNB54ZzqUtoaQ5iB9mMlRfSmI8HNpY2bVZCv24ExtRKhGZDSMI9RWRFyKl6Ohixchp7d0...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "award_amount": 64449934803.64,
      "collected_at": "2026-12-27T14:52:05+00:00",
      "currency": "USD",
      "license": "US-Public-Domain",
      "naics_code": "236220",
      "naics_name": "Commercial and Institutional Building Construction",
      "period_end": "2026-12-31",
      "period_start": "2025-10-01",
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
| `count` | Total number of industry entries returned in the current page. |
| `next_page_token` | Token string used to fetch the subsequent page of results. |
| `pagination.has_more` | Boolean indicating whether additional pages of results remain. |
| `results[].rank` | Position of the industry sorted by total award value. |
| `results[].naics_code` | Six-digit North American Industry Classification System code. |
| `results[].naics_name` | Official title of the NAICS industry category. |
| `results[].award_amount` | Total combined dollar value of contracts awarded in this industry for the period. |
| `results[].currency` | Currency code for the award amount, which is USD. |
| `results[].period_start` | First date included in the award aggregation period. |
| `results[].period_end` | Last date included in the award aggregation period. |

### Notes

- Dates must follow the YYYY-MM-DD format and cannot be earlier than 2007-10-01.
- Omitting start and end dates defaults the aggregation to the current federal fiscal year.
- Results return 20 items per page; pass next_page_token into page_token to retrieve the next page.
- Keywords must be between 3 and 100 characters in length.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-spending-by-industry.json`](../../../catalog/models/gov-contracts/us-spending-by-industry.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-spending-by-industry
