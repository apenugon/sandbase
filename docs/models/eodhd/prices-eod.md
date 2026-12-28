# EODHD Prices Eod API: pricing, parameters and code examples

`eodhd/prices-eod` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eodhd.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eodhd%2Fprices-eod#inspect)

**Price:** about $0.2 per call · **Modes:** sync

Read daily, weekly, or monthly OHLCV history with a split- and dividend-adjusted close for one stock, ETF, fund, index, forex pair, or cryptocurrency on 70+ exchanges.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fprices-eod#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eodhd%2Fprices-eod#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/prices-eod", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/prices-eod', {'ticker': 'AAPL'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eodhd/prices-eod", {
  "ticker": "AAPL"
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
	result, err := c.Run(ctx, "eodhd/prices-eod", sandbase.Params{
		"ticker": "AAPL",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eodhd/prices-eod` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Window end, YYYY-MM-DD, inclusive.  |
| `from` | string |  | Window start, YYYY-MM-DD, inclusive. Without from and to EODHD returns the whole history, which can be over 20,000 rows.  |
| `order` | string |  | a oldest first, d newest first. Default a.  |
| `period` | string |  | Bar size: d daily, w weekly, m monthly. Default d.  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

Returns historical end-of-day OHLCV price bars for stocks, ETFs, mutual funds, indices, forex pairs, and cryptocurrencies across global exchanges. Requests require a single ticker formatted with its exchange suffix, with optional parameters to constrain dates, choose bar intervals, and set sort order. Results include raw traded prices alongside split- and dividend-adjusted closing figures.

### Use cases

- Plotting split-adjusted historical performance charts for equities or ETFs over custom date intervals.
- Backtesting trading strategies that rely on daily, weekly, or monthly open, high, low, and close figures.
- Tracking multi-year trading volume trends adjusted for past share splits.
- Calculating total returns including dividends using adjusted close values.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/prices-eod" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `from` | string | No | Window start, YYYY-MM-DD, inclusive. Without from and to EODHD returns the whole history, which can be over 20,000 rows. |
| `to` | string | No | Window end, YYYY-MM-DD, inclusive. |
| `period` | string | No | Bar size: d daily, w weekly, m monthly. Default d. |
| `order` | string | No | a oldest first, d newest first. Default a. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "adjusted_close": 0.0981,
    "close": 28.7616,
    "date": "1980-12-12",
    "high": 28.8736,
    "low": 28.7616,
    "open": 28.7616,
    "volume": 469034069
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].date` | The trade date or the start date of the weekly/monthly period in YYYY-MM-DD format. |
| `[].open` | The unadjusted opening price traded during the bar period. |
| `[].high` | The highest unadjusted price traded during the bar period. |
| `[].low` | The lowest unadjusted price traded during the bar period. |
| `[].close` | The unadjusted closing price traded at the end of the bar period. |
| `[].adjusted_close` | The closing price retroactively adjusted for corporate actions such as stock splits and dividend payouts. |
| `[].volume` | Total number of shares, contracts, or units traded during the bar period, adjusted for splits. |

### Notes

- Specify tickers in `SYMBOL.EXCHANGE` format (e.g., `AAPL.US`, `BP.LSE`, or `EURUSD.FOREX`); comma-separated lists are not supported.
- Omitting the `from` and `to` parameters returns the entire available price history, which can span decades and exceed 20,000 bars.
- Weekly (`w`) and monthly (`m`) bars are indexed by the date of the first trading day in that period.
- To inspect the corporate actions modifying the adjusted close, consult [eodhd/corporate-actions-dividends](/apis/eodhd/corporate-actions-dividends) or [eodhd/corporate-actions-splits](/apis/eodhd/corporate-actions-splits).
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/prices-eod.json`](../../../catalog/models/eodhd/prices-eod.json) · Store page: https://www.sandbase.ai/model/eodhd/prices-eod
