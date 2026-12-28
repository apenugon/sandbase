# Hyperliquid Markets API: pricing, parameters and code examples

`hyperliquid/markets` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hyperliquid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fmarkets#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Start here to discover coin identifiers and read live funding and open interest.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Fmarkets#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Fmarkets#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/markets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/markets', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hyperliquid/markets", {});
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
	result, err := c.Run(ctx, "hyperliquid/markets", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hyperliquid/markets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dex` | string |  | HIP-3 builder dex name (e.g. xyz). Omit for the native dex. Pattern: ^[a-z0-9]{1,12}$.  |
| `coin` | string |  | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |

## Details

This endpoint returns live perpetual market metadata, pricing, and volume statistics across Hyperliquid's native exchange or specified HIP-3 builder exchanges. It delivers current mark, oracle, and mid prices along with hourly funding rates, open interest, and contract constraints. Requests can be sent with an empty body to fetch all markets, or filtered using specific coin and dex identifiers.

### Use cases

- Discover active market symbols, decimal precision rules, and maximum leverage limits before placing orders.
- Screen for funding rate arbitrage opportunities by evaluating current hourly funding rates and premiums.
- Monitor market depth and liquidity by tracking 24-hour notional trading volume and aggregate open interest.
- Retrieve current mark and oracle prices to calculate margin requirements and unrealized portfolio PnL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/markets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | No | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |
| `dex` | string | No | HIP-3 builder dex name (e.g. xyz). Omit for the native dex. Pattern: ^[a-z0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collateral_token": 0,
  "count": 235,
  "dex": null,
  "markets": [
    {
      "coin": "BTC",
      "day_base_vlm": "43254.11185",
      "day_ntl_vlm": "2073554489.0677118301",
      "dex": null,
      "funding": "-0.0000057771",
      "impact_pxs": [
        "47970.0"
      ],
      "is_delisted": false,
      "margin_mode": null,
      "margin_table_id": 56,
      "mark_px": "47970.0",
      "max_leverage": 40,
      "mid_px": "47970.5",
      "only_isolated": false,
      "open_interest": "42972.1532",
      "oracle_px": "47993.5",
      "premium": "-0.0004688135",
      "prev_day_px": "47926.0",
      "sz_decimals": 5,
      "url": "https://app.hyperliquid.xyz/trade/BTC"
    }
  ],
  "observed_at_ms": 1797196932943
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of market entries returned in the snapshot. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the market snapshot was captured. |
| `markets[].coin` | Market identifier string, such as a native perpetual ticker or a builder-prefixed contract name. |
| `markets[].mark_px` | Current mark price of the contract formatted as a string in quote currency units. |
| `markets[].oracle_px` | Current external oracle price formatted as a string in quote currency units. |
| `markets[].funding` | Current hourly funding rate represented as a signed decimal fraction. |
| `markets[].open_interest` | Total open interest outstanding expressed in base token units as a string. |
| `markets[].day_ntl_vlm` | Rolling 24-hour notional volume traded in USD/quote currency units as a string. |
| `markets[].max_leverage` | Maximum allowable leverage multiplier integer for the contract. |
| `markets[].sz_decimals` | Number of decimal places allowed for order position sizing. |

### Notes

- Omit parameters to return all native DEX contracts, pass `coin` to filter for a single pair, or specify `dex` to inspect a specific HIP-3 builder DEX.
- Quantitative figures such as prices, volumes, and funding rates are returned as numeric strings to preserve floating-point precision.
- This endpoint provides only the latest market snapshot; use [hyperliquid/funding-history](/apis/hyperliquid/funding-history) for past funding payments and [hyperliquid/candles](/apis/hyperliquid/candles) for historical OHLCV data.
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/markets.json`](../../../catalog/models/hyperliquid/markets.json) · Store page: https://www.sandbase.ai/model/hyperliquid/markets
