# CoinGecko Coin OHLC Chart by ID API: pricing, parameters and code examples

`coingecko/coins-ohlc` · data API · CoinGecko · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coingecko.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coingecko%2Fcoins-ohlc#inspect)

**Price:** $0.008 per call · **Modes:** sync

Get the OHLC chart (Open, High, Low, Close) of a coin based on particular coin ID

## Pricing

- **$0.008 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coingecko%2Fcoins-ohlc#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coingecko%2Fcoins-ohlc#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coingecko/coins-ohlc", "id": "bitcoin", "days": "1", "vs_currency": "usd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coingecko/coins-ohlc', {'id': 'bitcoin', 'days': '1', 'vs_currency': 'usd'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coingecko/coins-ohlc", {
  "id": "bitcoin",
  "days": "1",
  "vs_currency": "usd"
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
	result, err := c.Run(ctx, "coingecko/coins-ohlc", sandbase.Params{
		"id": "bitcoin",
		"days": "1",
		"vs_currency": "usd",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coingecko/coins-ohlc` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Coin ID. *refers to [`/coins/list`](/reference/coins-list). default `"bitcoin"` |
| `days` | string | yes | Data up to number of days ago. one of: `1`, `7`, `14`, `30`, `90`, `180`, `365`, `max`; default `"1"` |
| `interval` | string |  | Data interval, leave empty for auto granularity. one of: `daily`, `hourly` |
| `precision` | string |  | Decimal place for currency price value. one of: `full`, `0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10` … |
| `vs_currency` | string | yes | Target currency of price data. *refers to [`/simple/supported_vs_currencies`](/reference/simple-supported-currencies). default `"usd"` |

## Details

Returns OHLC (open, high, low, close) candle data for one coin as a list of arrays. Each array starts with a timestamp and is followed by numeric values in the currency you choose. It needs a CoinGecko coin `id`, a `days` range and a `vs_currency`.

### Use cases

- Draw a candlestick chart of Bitcoin for the last day or the last year.
- Compare a coin's trading range across 7, 30 or 90 day windows.
- Feed candles into a backtest or a technical indicator calculation.
- Store daily candles for a coin by setting `interval` to `daily`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coingecko/coins-ohlc" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "bitcoin", "days": "1", "vs_currency": "usd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `days` | string | Yes | Data up to number of days ago. |
| `id` | string | Yes | Coin ID. *refers to [`/coins/list`](/reference/coins-list). |
| `vs_currency` | string | Yes | Target currency of price data. *refers to [`/simple/supported_vs_currencies`](/reference/simple-supported-currencies). |
| `interval` | string | No | Data interval, leave empty for auto granularity. |
| `precision` | string | No | Decimal place for currency price value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  [
    1793604600000
  ]
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | One candle. The response is a top-level list of these arrays, ordered from oldest to newest. |
| `[][0]` | Candle timestamp as a Unix time in milliseconds, for example `1793604600000`. |
| `[][1] / [][2]` | Numeric values in the `vs_currency` you requested. The description says each candle holds open, high, low and close, but this sample shows only two values after the timestamp. Check the array length in your own response before you map positions to open, high, low and close. |

### Notes

- Get the `id` value (for example `bitcoin`) from [CoinGecko Coins List (ID Map)](/apis/coingecko/coins-list).
- Get valid `vs_currency` values (for example `usd`) from [CoinGecko Supported Currencies List](/apis/coingecko/simple-supported-vs-currencies).
- `days` accepts `1`, `7`, `14`, `30`, `90`, `180`, `365` or `max`. In the sample call with `days` set to `1`, the candles are 30 minutes apart (1,800,000 ms).
- For historical chart data instead of candles, call [CoinGecko Coin Historical Chart Data by ID](/apis/coingecko/coins-market-chart).

### Pricing

$0.008 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/coingecko/coins-ohlc.json`](../../../catalog/models/coingecko/coins-ohlc.json) · Store page: https://www.sandbase.ai/model/coingecko/coins-ohlc
