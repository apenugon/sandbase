# Yahoo Finance Institutional Holdings API: pricing, parameters and code examples

`yahoo-finance/institutional-holdings` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Finstitutional-holdings#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Get institutional ownership metrics, position changes, and top institutional holders for a US-listed stock ticker.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Finstitutional-holdings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Finstitutional-holdings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/institutional-holdings", "keyword": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/institutional-holdings', {'keyword': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/institutional-holdings", {
  "keyword": "AAPL"
});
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
	result, err := c.Run(ctx, "yahoo-finance/institutional-holdings", sandbase.Params{
		"keyword": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yahoo-finance/institutional-holdings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | One US-listed ticker, such as NVDA or BRK.B; a leading $ is removed. Pass one symbol, not a company name or a list. Only US-listed tickers are covered.  |

## Details

This endpoint returns institutional ownership totals, aggregate holder position adjustments, and a list of major institutional holders for a stock. It requires a single US-listed ticker symbol as the query keyword.

### Use cases

- Track overall institutional ownership percentages for US-listed companies.
- Identify the largest institutional shareholders and their total position values.
- Inspect the volume of shares acquired or liquidated by top funds in recent reporting periods.
- Compare the ratio of institutions increasing their holdings against those decreasing positions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/institutional-holdings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | One US-listed ticker, such as NVDA or BRK.B; a leading $ is removed. Pass one symbol, not a company name or a list. Only US-listed tickers are covered. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "institutional_holdings",
  "platform": "yahoo_finance",
  "results": {
    "decreased_holders": 3436,
    "decreased_shares": 227767936,
    "holders": 6531,
    "holdings_value_usd": 3859685000000,
    "increased_holders": 2696,
    "increased_shares": 276874524,
    "institutional_ownership_pct": 76.84,
    "new_holders": 180,
    "new_shares": 39476118,
    "platform": "yahoo_finance",
    "shares_held": 11165807728,
    "shares_outstanding": 14532000000,
    "sold_out_holders": 90,
    "sold_out_shares": 9575225,
    "symbol": "AAPL",
    "top_holders": [
      {
        "change_pct": 1.919,
        "change_shares": 26856752,
        "name": "Vanguard Group Inc",
        "reported_at": "2025-12-31",
        "shares": 1426283914,
        "value_usd": 493023561000
      }
    ],
    "unchanged_holders": 399,
    "unchanged_shares": 10661165268
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.symbol` | Stock ticker symbol evaluated in the query. |
| `results.holders` | Total count of institutional holders reported. |
| `results.institutional_ownership_pct` | Percentage of outstanding shares held by institutional entities. |
| `results.shares_held` | Total number of shares held across all institutional investors. |
| `results.shares_outstanding` | Total number of outstanding shares issued by the company. |
| `results.top_holders[].name` | Name of the institutional shareholder. |
| `results.top_holders[].shares` | Number of shares held by the institution. |
| `results.top_holders[].value_usd` | Total valuation of the institution's position in US dollars. |
| `results.top_holders[].change_shares` | Net change in share count compared to the prior reporting period. |
| `results.top_holders[].reported_at` | Filing or report date associated with the disclosed position. |

### Notes

- Only single US-listed ticker symbols are supported; company names or ticker lists are not accepted.
- A leading dollar sign in the ticker symbol is automatically ignored.
- For certain tickers, top holders may cap at 10 rows, and detailed change counts or aggregate values may be omitted.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/institutional-holdings.json`](../../../catalog/models/yahoo-finance/institutional-holdings.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/institutional-holdings
