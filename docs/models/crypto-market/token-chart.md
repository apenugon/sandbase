# Crypto Market Token Price History API: pricing, parameters and code examples

`crypto-market/token-chart` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-chart#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get historical USD price points and time series data for a specified cryptocurrency or token contract.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-chart#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-chart#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-chart", "token_param": "coingecko:bitcoin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-chart', {'token_param': 'coingecko:bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-chart", {
  "token_param": "coingecko:bitcoin"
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
	result, err := c.Run(ctx, "crypto-market/token-chart", sandbase.Params{
		"token_param": "coingecko:bitcoin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-chart` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 500. The default applies when you leave it out, and a call can return fewer rows. Larger values return 422.  |
| `period` | string |  | Spacing of token_chart points: 5m, 15m, 1h, 4h, 12h, 1d (default) or 1w. Quote times are not aligned to the clock, so two adjacent points can be slightly closer or further apart than this; go by price_at.  |
| `token_param` | string | yes | Tokens as chain:contract-address (such as ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7) or coingecko:id (such as coingecko:bitcoin). token_price takes up to 20, comma-separated; token_chart takes exactly one.…  |

## Details

This endpoint returns historical price data points for a single cryptocurrency token. Requests require a token identifier formatted as either a chain contract address or a CoinGecko ID. Optional parameters allow configuration of interval spacing and record limits.

### Use cases

- Rendering historical price charts across flexible intervals such as hours, days, or weeks.
- Evaluating asset volatility and return metrics across past date ranges.
- Auditing past cryptocurrency valuations at specific timestamps for accounting records.
- Backtesting automated market models against historical token price series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-chart" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"token_param": "coingecko:bitcoin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `token_param` | string | Yes | Tokens as chain:contract-address (such as ethereum:0xdac17f958d2ee523a2206206994597c13d831ec7) or coingecko:id (such as coingecko:bitcoin). token_price takes up to 20, comma-separated; token_chart takes exactly one. Other formats are rejected. |
| `period` | string | No | Spacing of token_chart points: 5m, 15m, 1h, 4h, 12h, 1d (default) or 1w. Quote times are not aligned to the clock, so two adjacent points can be slightly closer or further apart than this; go by price_at. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 500. The default applies when you leave it out, and a call can return fewer rows. Larger values return 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_chart",
  "count": 30,
  "platform": "crypto_market",
  "results": [
    {
      "platform": "crypto_market",
      "price_at": "2026-12-01T05:00:00+00:00",
      "price_usd": 60547.48309768728,
      "symbol": "BTC",
      "token": "coingecko:bitcoin"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The query type executed for the request. |
| `count` | The total number of price records returned. |
| `platform` | The platform identifier associated with the request. |
| `results[]` | The list of historical token price observations. |
| `results[].price_at` | The ISO 8601 timestamp for the recorded price point. |
| `results[].price_usd` | The price of the token in US dollars at the given timestamp. |
| `results[].symbol` | The ticker symbol of the token, which may be absent. |
| `results[].token` | The token identifier associated with the record. |

### Notes

- Supply exactly one token formatted as chain:contract-address or coingecko:id.
- The limit parameter accepts integers between 1 and 500, and values exceeding 500 return a 422 error.
- Adjacent points may be spaced further apart than the specified period if finer data points are unavailable, yielding fewer rows than requested.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-chart.json`](../../../catalog/models/crypto-market/token-chart.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-chart
