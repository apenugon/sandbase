# Hyperliquid Predicted Fundings API: pricing, parameters and code examples

`hyperliquid/predicted-fundings` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hyperliquid.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hyperliquid%2Fpredicted-fundings#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Compare upcoming funding across venues or fetch the next Hyperliquid funding for all coins in one call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Fpredicted-fundings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hyperliquid%2Fpredicted-fundings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/predicted-fundings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/predicted-fundings', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hyperliquid/predicted-fundings", {});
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
	result, err := c.Run(ctx, "hyperliquid/predicted-fundings", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hyperliquid/predicted-fundings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `coin` | string |  | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |

## Details

This API returns predicted upcoming funding rates, settlement intervals, and next funding timestamps for perpetual contracts on Hyperliquid alongside corresponding markets on Binance and Bybit. It accepts an optional coin parameter to filter for a specific market, or returns all active markets in a single payload when omitted.

### Use cases

- Identify cross-exchange funding rate arbitrage opportunities between Hyperliquid, Binance, and Bybit.
- Forecast carry costs or yield for open perpetual positions before the next settlement window.
- Track differing settlement cadences across venues, such as 1-hour Hyperliquid cycles versus 4-hour or 8-hour cycles on other exchanges.
- Scan and rank all supported perpetuals by upcoming funding magnitude in a single request.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/predicted-fundings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | No | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 235,
  "observed_at_ms": 1797196933962,
  "rows": [
    {
      "coin": "0G",
      "venues": [
        {
          "funding_interval_hours": 4,
          "funding_rate": "0.00003177",
          "next_funding_time": 1797206400000,
          "venue": "BinPerp"
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of coin records returned in the response. |
| `observed_at_ms` | Unix timestamp in milliseconds at which the funding data snapshot was recorded. |
| `rows[]` | List of market entries containing multi-venue funding rate projections. |
| `rows[].coin` | Market identifier formatted according to Hyperliquid convention (e.g., BTC, xyz:TSLA, or PURR/USDC). |
| `rows[].venues[]` | Array of comparative funding data for the market across different derivative venues. |
| `rows[].venues[].venue` | Name of the exchange venue, such as HlPerp, BinPerp, or BybitPerp. |
| `rows[].venues[].funding_rate` | Predicted funding rate for the upcoming period, represented as a signed decimal string. |
| `rows[].venues[].funding_interval_hours` | Number of hours between funding rate settlements on the given venue. |
| `rows[].venues[].next_funding_time` | Unix timestamp in milliseconds indicating when the next funding settlement will occur. |

### Notes

- The coin parameter accepts native perpetuals (e.g., BTC), HIP-3 dex-prefixed builder assets (e.g., xyz:TSLA), and spot tickers or indexes.
- Settlement intervals vary by venue: Hyperliquid perps settle every 1 hour, while Binance and Bybit typically settle every 4 or 8 hours.
- To analyze settled historical rates rather than predicted future rates, use [hyperliquid/funding-history](/apis/hyperliquid/funding-history).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/predicted-fundings.json`](../../../catalog/models/hyperliquid/predicted-fundings.json) · Store page: https://www.sandbase.ai/model/hyperliquid/predicted-fundings
