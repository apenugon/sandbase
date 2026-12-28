# Crypto Market Exchange Trading Pairs API: pricing, parameters and code examples

`crypto-market/exchange-markets` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fexchange-markets#inspect)

**Price:** $0.012063 per run in this example (actual price may vary) · **Modes:** sync

List trading pairs for a specified cryptocurrency exchange along with prices, volumes, and market depth metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fexchange-markets#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fexchange-markets#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/exchange-markets", "slug": "binance"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/exchange-markets', {'slug': 'binance'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/exchange-markets", {
  "slug": "binance"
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
	result, err := c.Run(ctx, "crypto-market/exchange-markets", sandbase.Params{
		"slug": "binance",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/exchange-markets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `slug` | string | yes | Short name of the exchange, such as binance or coinbase-exchange.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |
| `market_type` | string |  | Kind of market: spot (default), perpetual or futures.  |

## Details

This endpoint returns active trading pairs from a single exchange identified by its slug. Users can filter by market types such as spot, perpetual, or futures. Responses include price levels, 24-hour volume figures, and two percent order book depth metrics.

### Use cases

- Compare order book depth across multiple trading pairs on a single exchange.
- Monitor 24-hour trading volumes for spot or futures markets.
- Identify available base and quote asset pairings supported by an exchange.
- Track current asset prices across various market types on a given platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/exchange-markets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"slug": "binance"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `slug` | string | Yes | Short name of the exchange, such as binance or coinbase-exchange. |
| `market_type` | string | No | Kind of market: spot (default), perpetual or futures. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "exchange_markets",
  "count": 20,
  "next_page_token": "pt1.QCiW4ijvmor_BouENLSlz_LB3H4F58rzZ1sZ3Uny6jB8mNSmKSYy9iozGudQn1n7BhA2OhUGfjxc_674TbObTZYaSVcTJoCugnic5N8XBrl-96Icaxb1JBMYZptD7q3bnasfipJwg6e7QnZ2aKih-Jtsl...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "base_symbol": "BTC",
      "collected_at": "2026-12-27T18:13:39+00:00",
      "depth_minus_2pct_usd": 15785820.56580993,
      "depth_plus_2pct_usd": 33267415.87406977,
      "exchange_id": "270",
      "exchange_name": "Binance",
      "exchange_slug": "binance",
      "fee_type": "percentage",
      "is_verified": true,
      "liquidity_score": 1093,
      "market_id": "9933",
      "market_pair": "BTC/USDT",
      "market_score": 9.9763,
      "market_type": "spot",
      "market_url": "https://www.binance.com/en/trade/BTC_USDT?ref=40896146",
      "platform": "crypto_market",
      "price_usd": 50156.96409124,
      "quote_symbol": "USDT",
      "rank": 1,
      "updated_at": "2026-12-27T18:11:42+00:00",
      "volume_24h_usd": 614508911.233792,
      "volume_base": 12250.88970848
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Identifier used as the page_token input to fetch the next set of markets. |
| `pagination.has_more` | Boolean flag showing whether additional market pages remain. |
| `results[].market_pair` | Trading pair label showing the base and quote asset symbols. |
| `results[].market_type` | Classification of the market, including spot, perpetual, or futures. |
| `results[].price_usd` | Current trading price converted into USD. |
| `results[].volume_24h_usd` | Total trading volume recorded over the trailing 24 hours denominated in USD. |
| `results[].depth_plus_2pct_usd` | Order book bid depth within two percent above the current market price in USD. |
| `results[].depth_minus_2pct_usd` | Order book ask depth within two percent below the current market price in USD. |
| `results[].liquidity_score` | Numerical score representing the liquidity level of the pair. |

### Notes

- Each request yields up to 20 trading pairs per page.
- To access the next page, pass next_page_token back as the page_token parameter using the exact same filters.
- The market_type parameter defaults to spot if left unspecified, but perpetual and futures are also accepted.
- The final page of results contains no next_page_token.

### Pricing

$0.012063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/exchange-markets.json`](../../../catalog/models/crypto-market/exchange-markets.json) · Store page: https://www.sandbase.ai/model/crypto-market/exchange-markets
