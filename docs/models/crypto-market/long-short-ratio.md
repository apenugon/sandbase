# Crypto Market Long/Short Ratio API: pricing, parameters and code examples

`crypto-market/long-short-ratio` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Flong-short-ratio#inspect)

**Price:** $0.003605 per run in this example (actual price may vary) · **Modes:** sync

Get the ratio of long versus short accounts for cryptocurrency perpetual contracts over time. Provide a coin symbol and an optional time interval to retrieve the latest 100 data points.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003605)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Flong-short-ratio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Flong-short-ratio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/long-short-ratio", "symbol": "BTC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/long-short-ratio', {'symbol': 'BTC'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/long-short-ratio", {
  "symbol": "BTC"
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
	result, err := c.Run(ctx, "crypto-market/long-short-ratio", sandbase.Params{
		"symbol": "BTC",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/long-short-ratio` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string |  | Time between points: 5m, 1h (default) or 1d.  |
| `symbol` | string | yes | Coin, such as BTC or ETH.  |

## Details

This endpoint returns historical long-to-short position ratios for perpetual contracts across various cryptocurrencies. It outputs the most recent 100 observations grouped by intervals of five minutes, one hour, or one day. Requests require a coin symbol such as BTC or ETH, alongside an optional interval parameter.

### Use cases

- Track changes in trader market sentiment over time for major cryptocurrencies.
- Incorporate perpetual position imbalances into automated algorithmic trading indicators.
- Chart long versus short account distributions on market analytics dashboards.
- Backtest trading models against historical account positioning data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/long-short-ratio" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "BTC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `symbol` | string | Yes | Coin, such as BTC or ETH. |
| `period` | string | No | Time between points: 5m, 1h (default) or 1d. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "long_short_ratio",
  "count": 100,
  "platform": "crypto_market",
  "results": [
    {
      "collected_at": "2026-12-27T18:13:42+00:00",
      "long_short_ratio": 1.49,
      "period": "1H",
      "platform": "crypto_market",
      "recorded_at": "2026-12-27T18:00:00+00:00",
      "symbol": "BTC"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The identifier of the executed API action. |
| `count` | The total number of records returned in the response. |
| `platform` | The name of the platform providing the data. |
| `results[]` | The list of historical long-to-short ratio measurements. |
| `results[].collected_at` | The timestamp when the data point was gathered. |
| `results[].long_short_ratio` | The ratio of accounts holding long positions relative to short positions. |
| `results[].period` | The time aggregation interval applied to the data point. |
| `results[].recorded_at` | The timestamp marking the start of the measured interval. |
| `results[].symbol` | The cryptocurrency trading symbol. |

### Notes

- The period parameter accepts '5m', '1h', or '1d', defaulting to '1h' if omitted.
- Responses return a fixed batch of up to 100 recent data points.
- Timestamps are provided in ISO 8601 format with UTC time zone offsets.

### Pricing

$0.003605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/long-short-ratio.json`](../../../catalog/models/crypto-market/long-short-ratio.json) · Store page: https://www.sandbase.ai/model/crypto-market/long-short-ratio
