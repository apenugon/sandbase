# Crypto Market Live Order Book API: pricing, parameters and code examples

`crypto-market/order-book` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Forder-book#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get live crypto order book depth, top bid and ask quotes, and spread metrics for a chosen market across supported exchanges.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Forder-book#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Forder-book#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/order-book", "symbol": "BTC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/order-book', {'symbol': 'BTC'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/order-book", {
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
	result, err := c.Run(ctx, "crypto-market/order-book", sandbase.Params{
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

Same call via the path form: `POST /v1/api/crypto-market/order-book` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `symbol` | string | yes | Market to read: a coin such as BTC on Hyperliquid, a pair such as BTC-USD on Coinbase and Kraken.  |
| `exchange` | string |  | Exchange: hyperliquid (default), coinbase or kraken.  |

## Details

This endpoint returns current market depth, best bid and ask levels, and spread metrics for a specified trading pair. It supports Hyperliquid, Coinbase, and Kraken exchanges. Queries require a market symbol and accept an optional exchange parameter.

### Use cases

- Analyze market liquidity and depth across up to 50 bid and ask tiers.
- Monitor real-time bid-ask spreads and basis point variations for trade timing.
- Track aggregate order counts at critical price thresholds.
- Compare current order book pricing across different exchanges for the same asset.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/order-book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "BTC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `symbol` | string | Yes | Market to read: a coin such as BTC on Hyperliquid, a pair such as BTC-USD on Coinbase and Kraken. |
| `exchange` | string | No | Exchange: hyperliquid (default), coinbase or kraken. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "order_book",
  "platform": "crypto_market",
  "results": {
    "asks": [
      {
        "orders_count": 2,
        "price": 50200,
        "size": 1.65481
      }
    ],
    "best_ask": 50200,
    "best_bid": 50199,
    "bids": [
      {
        "orders_count": 124,
        "price": 50199,
        "size": 40.25375
      }
    ],
    "collected_at": "2026-12-27T18:13:40+00:00",
    "exchange": "hyperliquid",
    "platform": "crypto_market",
    "spread": 1,
    "spread_bps": 0.1992,
    "symbol": "BTC",
    "updated_at": "2026-12-27T18:13:40+00:00"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.symbol` | The market symbol queried. |
| `results.exchange` | The exchange providing the market data. |
| `results.best_bid` | The highest active buy price available in the book. |
| `results.best_ask` | The lowest active sell price available in the book. |
| `results.spread` | The numerical difference between the best ask and the best bid. |
| `results.spread_bps` | The bid-ask spread expressed in basis points. |
| `results.bids[].price` | The price tier for the bid order level. |
| `results.bids[].size` | The total asset volume available at this bid level. |
| `results.bids[].orders_count` | The total number of individual buy orders at this price tier. |
| `results.asks[].price` | The price tier for the ask order level. |

### Notes

- Symbol format depends on the selected exchange, accepting single asset symbols like BTC on Hyperliquid and pairs like BTC-USD on Coinbase or Kraken.
- The exchange parameter defaults to hyperliquid when left unspecified.
- The order book lists up to 50 price levels on both the bid and ask sides.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/order-book.json`](../../../catalog/models/crypto-market/order-book.json) · Store page: https://www.sandbase.ai/model/crypto-market/order-book
