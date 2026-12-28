# Crypto Market Exchange Candles API: pricing, parameters and code examples

`crypto-market/klines` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fklines#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get historical candlestick records for trading pairs across supported cryptocurrency exchanges. Input a market symbol alongside an optional exchange identifier and time interval.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fklines#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fklines#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/klines", "symbol": "BTC-USDT"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/klines', {'symbol': 'BTC-USDT'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/klines", {
  "symbol": "BTC-USDT"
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
	result, err := c.Run(ctx, "crypto-market/klines", sandbase.Params{
		"symbol": "BTC-USDT",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/klines` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `symbol` | string | yes | Trading pair, such as BTC-USDT on OKX or BTC-USD on Coinbase and Kraken.  |
| `exchange` | string |  | Exchange: okx (default), coinbase or kraken.  |
| `interval` | string |  | Length of one candle: 1m, 5m, 15m, 1h (default), 4h or 1d.  |

## Details

This endpoint returns open, high, low, close, and volume values for a chosen cryptocurrency trading pair. It retrieves up to 200 candles ordered from newest to oldest for exchanges such as OKX, Coinbase, and Kraken. Requests require a trading pair symbol and accept custom time intervals ranging from one minute to one day.

### Use cases

- Calculate technical analysis indicators like moving averages and relative strength indexes.
- Display interactive candlestick charts on financial market tracking dashboards.
- Evaluate recent price volatility before executing automated trading strategies.
- Track trading volume trends across base and quote currencies over specific timeframes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/klines" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "BTC-USDT"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `symbol` | string | Yes | Trading pair, such as BTC-USDT on OKX or BTC-USD on Coinbase and Kraken. |
| `exchange` | string | No | Exchange: okx (default), coinbase or kraken. |
| `interval` | string | No | Length of one candle: 1m, 5m, 15m, 1h (default), 4h or 1d. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "klines",
  "count": 100,
  "platform": "crypto_market",
  "results": [
    {
      "close": 50219.3,
      "collected_at": "2026-12-27T18:13:40+00:00",
      "high": 50248,
      "is_closed": false,
      "low": 50085.7,
      "open": 50179.1,
      "platform": "crypto_market",
      "started_at": "2026-12-27T18:00:00+00:00",
      "volume_base": 51.11044435,
      "volume_quote": 2563832.165514178
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of candlestick records returned in the response. |
| `results[].open` | Opening price of the trading pair at the start of the interval. |
| `results[].high` | Highest traded price recorded during the candle interval. |
| `results[].low` | Lowest traded price recorded during the candle interval. |
| `results[].close` | Closing or most recent price recorded during the candle interval. |
| `results[].is_closed` | Boolean flag indicating whether the candle interval has ended or remains open. |
| `results[].started_at` | ISO 8601 timestamp marking the beginning of the candle timeframe. |
| `results[].volume_base` | Total trading volume denominated in the base asset during the interval. |
| `results[].volume_quote` | Total trading volume denominated in the quote asset during the interval. |

### Notes

- The exchange defaults to OKX if unspecified, with Coinbase and Kraken as alternative options.
- Interval accepts values of 1m, 5m, 15m, 1h, 4h, or 1d, defaulting to 1h.
- The first item in the results array is the newest candle and is currently open.
- Querying a pair not listed by the selected exchange returns an empty results list.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/klines.json`](../../../catalog/models/crypto-market/klines.json) · Store page: https://www.sandbase.ai/model/crypto-market/klines
