# Crypto Market Perpetual Funding Rates API: pricing, parameters and code examples

`crypto-market/perp-funding` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fperp-funding#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

List perpetual contract funding rates, open interest, and pricing across supported exchanges like Hyperliquid and OKX, filtered by optional coin symbol.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fperp-funding#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fperp-funding#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/perp-funding"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/perp-funding', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/perp-funding", {});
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
	result, err := c.Run(ctx, "crypto-market/perp-funding", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/perp-funding` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `symbol` | string |  | Coin such as BTC. Leave it out on Hyperliquid to get up to 100 markets at once.  |
| `exchange` | string |  | Exchange: hyperliquid (default) or okx.  |

## Details

This endpoint returns perpetual contract funding rates, mark prices, and open interest metrics. Users can specify an exchange such as Hyperliquid or OKX, and optionally filter by a specific coin symbol. If no symbol is specified on Hyperliquid, the endpoint returns up to 100 active markets at once.

### Use cases

- Track funding rate arbitrage opportunities between exchanges and spot markets.
- Monitor total open interest in USD across major perpetual trading pairs.
- Observe mark price deviations relative to oracle prices and previous day levels.
- Screen top perpetual contracts ranked by volume and open interest.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/perp-funding" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `exchange` | string | No | Exchange: hyperliquid (default) or okx. |
| `symbol` | string | No | Coin such as BTC. Leave it out on Hyperliquid to get up to 100 markets at once. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "perp_funding",
  "count": 100,
  "platform": "crypto_market",
  "results": [
    {
      "collected_at": "2026-12-27T18:13:41+00:00",
      "exchange": "hyperliquid",
      "funding_rate": 1.25e-05,
      "mark_price": 50200,
      "max_leverage": 40,
      "open_interest_base": 50803.7857800001,
      "open_interest_usd": 2550350046.16,
      "oracle_price": 50211.8,
      "platform": "crypto_market",
      "premium_rate": -0.0002350045,
      "previous_day_price": 49555,
      "rank": 1,
      "symbol": "BTC",
      "updated_at": "2026-12-27T18:13:41+00:00",
      "volume_24h_usd": 1666144749.7108104
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of market results returned in the response. |
| `results[].symbol` | Ticker symbol of the underlying cryptocurrency. |
| `results[].exchange` | Name of the derivatives exchange providing the contract data. |
| `results[].funding_rate` | Current funding rate applied to the perpetual contract. |
| `results[].mark_price` | Current mark price of the contract. |
| `results[].open_interest_usd` | Total open interest measured in USD. |
| `results[].oracle_price` | Reference oracle price for the perpetual contract. |
| `results[].volume_24h_usd` | Trading volume over the preceding 24 hours in USD. |
| `results[].max_leverage` | Maximum allowable leverage for the contract. |

### Notes

- Supported exchange values include 'hyperliquid' (default) and 'okx'.
- Omitting the symbol parameter on Hyperliquid yields up to 100 markets.
- Providing a symbol targets a specific coin contract.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/perp-funding.json`](../../../catalog/models/crypto-market/perp-funding.json) · Store page: https://www.sandbase.ai/model/crypto-market/perp-funding
