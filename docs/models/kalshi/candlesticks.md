# Kalshi Market Price Candles API: pricing, parameters and code examples

`kalshi/candlesticks` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fcandlesticks#inspect)

**Price:** $0.010209 per run in this example (actual price may vary) · **Modes:** sync

Get historical price candlesticks and trade volume for a specific Kalshi market ticker over time.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcandlesticks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcandlesticks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/candlesticks", "ticker": "KXFEDDECISION-27JAN-H25"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/candlesticks', {'ticker': 'KXFEDDECISION-27JAN-H25'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/candlesticks", {
  "ticker": "KXFEDDECISION-27JAN-H25"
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
	result, err := c.Run(ctx, "kalshi/candlesticks", sandbase.Params{
		"ticker": "KXFEDDECISION-27JAN-H25",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/candlesticks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `ticker` | string | yes | A market ticker such as KXFEDDECISION-27JAN-H25: the ticker on markets rows or inside event_detail.  |
| `interval` | string |  | Length of one candle: minute, hour (default) or day.  |
| `lookback_hours` | integer |  | How many hours back to read, 1 to 2160. Left out, minute candles cover 24 hours, hour candles 7 days and day candles 30 days.  |

## Details

Returns historical open, high, low, and close prices for a single Kalshi market, sorted with the oldest candle first. Requests require a market ticker and accept optional interval durations and lookback windows. Intervals without trade activity omit execution prices while preserving closing bid and ask values.

### Use cases

- Plot open, high, low, and close price charts for contract price trends.
- Track trading volume and open interest changes across hourly or daily windows.
- Inspect closing bid and ask spreads across intervals with zero executed trades.
- Backtest prediction market trading strategies against historical price movements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/candlesticks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "KXFEDDECISION-27JAN-H25"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | A market ticker such as KXFEDDECISION-27JAN-H25: the ticker on markets rows or inside event_detail. |
| `interval` | string | No | Length of one candle: minute, hour (default) or day. |
| `lookback_hours` | integer | No | How many hours back to read, 1 to 2160. Left out, minute candles cover 24 hours, hour candles 7 days and day candles 30 days. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "candlesticks",
  "count": 166,
  "platform": "kalshi",
  "results": [
    {
      "close": 0.84,
      "high": 0.85,
      "low": 0.84,
      "open": 0.84,
      "open_interest": 948066.97,
      "platform": "kalshi",
      "previous": 0.85,
      "ticker": "KXFEDDECISION-27JAN-H25",
      "time_at": "2026-12-20T19:00:00+00:00",
      "volume": 11.51,
      "yes_ask_close": 0.85,
      "yes_bid_close": 0.84
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of candlestick records returned in the response. |
| `results[].ticker` | The market ticker symbol for the candle data. |
| `results[].time_at` | The timestamp for the start of the candlestick interval. |
| `results[].open` | The first executed trade price during the candle period. |
| `results[].high` | The highest executed trade price during the candle period. |
| `results[].low` | The lowest executed trade price during the candle period. |
| `results[].close` | The last executed trade price during the candle period. |
| `results[].volume` | The total volume traded during the candle interval. |
| `results[].open_interest` | The total active open interest at the close of the interval. |
| `results[].yes_bid_close` | The final yes bid price recorded at the end of the interval. |

### Notes

- Interval options include 'minute', 'hour', and 'day', with 'hour' applied by default.
- When lookback_hours is omitted, minute intervals return 24 hours, hour intervals return 7 days, and day intervals return 30 days.
- Periods with no executed trades lack open, high, low, and close values, but still include yes_bid_close and yes_ask_close.
- Results are ordered chronologically, starting from the oldest candle.

### Pricing

$0.010209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/candlesticks.json`](../../../catalog/models/kalshi/candlesticks.json) · Store page: https://www.sandbase.ai/model/kalshi/candlesticks
