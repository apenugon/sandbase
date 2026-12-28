# Yahoo Finance Earnings and EPS Estimates API: pricing, parameters and code examples

`yahoo-finance/earnings` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Fearnings#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Get upcoming earnings announcement dates, analyst coverage counts, and historical quarterly EPS data for a US-listed ticker.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Fearnings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Fearnings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/earnings", "keyword": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/earnings', {'keyword': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/earnings", {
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
	result, err := c.Run(ctx, "yahoo-finance/earnings", sandbase.Params{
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

Same call via the path form: `POST /v1/api/yahoo-finance/earnings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | One US-listed ticker, such as AAPL or BRK.B; a leading $ is removed. Pass one symbol, not a company name or a list. Only US-listed tickers are covered.  |

## Details

This endpoint returns quarterly earnings performance, consensus estimates, and scheduled reporting dates for US-listed equities. Queries require a single ticker symbol passed through the keyword parameter. Data points like the next report date and analyst count become available once the company formally schedules its earnings release.

### Use cases

- Track scheduled earnings release dates across a portfolio of US equities.
- Compare consensus EPS estimates against actual reported figures across previous quarters.
- Calculate historical earnings surprise amounts for quantitative financial models.
- Monitor changes in analyst coverage counts ahead of upcoming quarterly reports.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/earnings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | One US-listed ticker, such as AAPL or BRK.B; a leading $ is removed. Pass one symbol, not a company name or a list. Only US-listed tickers are covered. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "earnings",
  "platform": "yahoo_finance",
  "results": {
    "analyst_count": 10,
    "next_earnings_date": "2027-02-04",
    "platform": "yahoo_finance",
    "quarters": [
      {
        "eps_actual": 2.84,
        "eps_estimate": 2.65,
        "eps_surprise": 0.19,
        "period": "Dec 2025",
        "status": "reported"
      }
    ],
    "symbol": "AAPL"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.symbol` | The US-listed equity ticker symbol evaluated in the query. |
| `results.next_earnings_date` | The scheduled date for the next quarterly earnings announcement. |
| `results.analyst_count` | The number of analysts contributing to the upcoming consensus estimate. |
| `results.quarters[]` | A list of past and future quarters containing earnings metrics. |
| `results.quarters[].period` | The month and year designating the quarterly reporting period. |
| `results.quarters[].status` | The reporting state of the quarter, such as reported. |
| `results.quarters[].eps_estimate` | The consensus earnings per share forecast for the specified quarter. |
| `results.quarters[].eps_actual` | The reported earnings per share, which reflects GAAP figures for some issuers and adjusted figures for others. |
| `results.quarters[].eps_surprise` | The difference between the actual reported earnings per share and the consensus estimate. |

### Notes

- Only individual US-listed tickers are supported; pass a single symbol without company names or comma-separated lists.
- A leading dollar sign on the ticker is automatically stripped.
- Fields for next report date, timing, and analyst count appear only after an official announcement, usually within seven weeks of the event.
- Some tickers return only the next two future quarters instead of historical reporting periods.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/earnings.json`](../../../catalog/models/yahoo-finance/earnings.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/earnings
