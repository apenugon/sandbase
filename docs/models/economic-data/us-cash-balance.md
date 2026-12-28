# Economic Data US Treasury Cash Balance API: pricing, parameters and code examples

`economic-data/us-cash-balance` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-cash-balance#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

Get daily cash account statements from the US Treasury, including opening balances, closing balances, deposits, and withdrawals.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-cash-balance#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-cash-balance#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/us-cash-balance"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/us-cash-balance', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/us-cash-balance", {});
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
	result, err := c.Run(ctx, "economic-data/us-cash-balance", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/us-cash-balance` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `line` | string |  | One line of the statement: opening_balance, closing_balance, deposits or withdrawals. Leave it out for all.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2026-01-31.  |

## Details

This endpoint returns daily records for the US Treasury General Account, with figures reported in millions of US dollars. You can filter results by statement line or request entries starting from a specific date. Each response supplies up to 20 records ordered newest first, with a token to request the next page.

### Use cases

- Track daily changes in the US Treasury General Account liquidity balance.
- Monitor federal deposit and withdrawal flows across the fiscal year.
- Compare month-to-date cash movements against prior reporting periods.
- Feed daily government cash position data into macroeconomic models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/us-cash-balance" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `line` | string | No | One line of the statement: opening_balance, closing_balance, deposits or withdrawals. Leave it out for all. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2026-01-31. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_cash_balance",
  "count": 20,
  "next_page_token": "pt1.HhPLkKS2C5FYr3E0qb5MQH-2uUv4IB37YQkBWVD9UlOdzmv-tcNtYBCByGstBAlQSIOTnY00NZSw_KeL_zxmuM-4pfwxvHH8_mxh_KzgPrSABVCyNd0jv9DfSuZ38-0Wn8GqnAp70XTgsRc60Bw7L-1O_...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "economic_data",
  "results": [
    {
      "account_type": "Treasury General Account (TGA) Opening Balance",
      "attribution": "Source: U.S. Department of the Treasury, Fiscal Data (https://fiscaldata.treasury.gov), Public Domain.",
      "collected_at": "2026-12-27T14:50:02+00:00",
      "fiscal_year_musd": 984046,
      "license": "US-Public-Domain",
      "month_musd": 1031763,
      "platform": "economic_data",
      "rank": 1,
      "record_date": "2026-12-23",
      "source": "us_treasury",
      "today_musd": 905768,
      "total_count": 16886
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of records returned in the current page. |
| `next_page_token` | Token passed to the next request to fetch the subsequent page of results. |
| `pagination.has_more` | Indicator of whether additional pages are available. |
| `results[].account_type` | Description of the account line item, such as opening balance or total deposits. |
| `results[].record_date` | Date of the daily statement in YYYY-MM-DD format. |
| `results[].today_musd` | Reported amount for the specific day in millions of US dollars. |
| `results[].month_musd` | Month-to-date cumulative total in millions of US dollars. |
| `results[].fiscal_year_musd` | Fiscal-year-to-date cumulative total in millions of US dollars. |
| `results[].total_count` | Total number of available records matching the query across all pages. |

### Notes

- Monetary values are reported in millions of US dollars.
- To request the next page, pass next_page_token into page_token while keeping all other parameters identical.
- Omit the line parameter to receive all account lines, or specify opening_balance, closing_balance, deposits, or withdrawals.
- Start dates follow standard calendar format, such as 2026-01-31.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/us-cash-balance.json`](../../../catalog/models/economic-data/us-cash-balance.json) · Store page: https://www.sandbase.ai/model/economic-data/us-cash-balance
