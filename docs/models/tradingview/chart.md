# TradingView Chart API: pricing, parameters and code examples

`tradingview/chart` · data API · TradingView · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tradingview.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tradingview%2Fchart#inspect)

**Price:** $0.03 per call · **Modes:** sync

Get recent OHLC bar data for a forex pair at the specified interval.

## Pricing

- **$0.03 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tradingview%2Fchart#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tradingview%2Fchart#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tradingview/chart", "bars": 10, "symbol": "EURUSD", "exchange": "FX", "interval": "1m"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tradingview/chart', {'bars': 10, 'symbol': 'EURUSD', 'exchange': 'FX', 'interval': '1m'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tradingview/chart", {
  "bars": 10,
  "symbol": "EURUSD",
  "exchange": "FX",
  "interval": "1m"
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
	result, err := c.Run(ctx, "tradingview/chart", sandbase.Params{
		"bars": 10,
		"symbol": "EURUSD",
		"exchange": "FX",
		"interval": "1m",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tradingview/chart` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bars` | integer |  | Maximum number of bars to return (1-30). Fewer bars may be returned depending on available data. default `10` |
| `symbol` | string |  | Forex pair symbol (e.g., EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, NZDUSD, EURGBP, EURJPY) default `"EURUSD"` |
| `exchange` | string |  | Exchange/data source (FX, OANDA, FX_IDC) one of: `FX`, `OANDA`, `FX_IDC`; default `"FX"` |
| `interval` | string |  | Bar interval/timeframe one of: `1m`, `5m`, `15m`, `1H`, `4H`, `1D`, `1W`; default `"1D"` |

## Details

Get recent OHLC bar data for a forex pair at the specified interval.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "tradingview/chart", "bars": 10, "symbol": "EURUSD", "exchange": "FX", "interval": "1m"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bars` | integer | No | Maximum number of bars to return (1-30). Fewer bars may be returned depending on available data. |
| `exchange` | string | No | Exchange/data source (FX, OANDA, FX_IDC) One of: `FX`, `OANDA`, `FX_IDC`. |
| `interval` | string | No | Bar interval/timeframe One of: `1m`, `5m`, `15m`, `1H`, `4H`, `1D`, `1W`. |
| `symbol` | string | No | Forex pair symbol (e.g., EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, NZDUSD, EURGBP, EURJPY) |

### Pricing

Flat $0.03 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tradingview/chart.json`](../../../catalog/models/tradingview/chart.json) · Store page: https://www.sandbase.ai/model/tradingview/chart
