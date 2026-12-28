# Crypto Market Daily Token Supply API: pricing, parameters and code examples

`crypto-market/token-supply-history` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-supply-history#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

Look up daily historical token supply metrics, circulating percentages, and market valuations for a specific cryptocurrency symbol.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-supply-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-supply-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-supply-history", "symbol": "ARB"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-supply-history', {'symbol': 'ARB'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-supply-history", {
  "symbol": "ARB"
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
	result, err := c.Run(ctx, "crypto-market/token-supply-history", sandbase.Params{
		"symbol": "ARB",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-supply-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Last date, YYYY-MM-DD in UTC, inclusive; today when left out.  |
| `from` | string |  | First date, YYYY-MM-DD in UTC, inclusive; 90 days in total up to to when left out. A range of more than 400 days returns 422, so split longer periods into several calls.  |
| `symbol` | string | yes | Token symbol, such as ARB, OP or BTC. When several tokens share a symbol, the largest by market cap is used; name and slug in the rows tell you which. An unknown symbol returns an empty result.  |

## Details

This endpoint returns daily records of token supply metrics, market capitalization, and trading volume ordered chronologically. It requires a token symbol and accepts optional start and end date filters. When dates are omitted, the response defaults to the last 90 days.

### Use cases

- Track circulating supply expansion and token dilution over time.
- Plot daily historical market capitalization against circulating token counts.
- Audit token unlock schedules by monitoring sudden changes in circulating supply.
- Correlate daily trading volume with token issuance rates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-supply-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"symbol": "ARB"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `symbol` | string | Yes | Token symbol, such as ARB, OP or BTC. When several tokens share a symbol, the largest by market cap is used; name and slug in the rows tell you which. An unknown symbol returns an empty result. |
| `from` | string | No | First date, YYYY-MM-DD in UTC, inclusive; 90 days in total up to to when left out. A range of more than 400 days returns 422, so split longer periods into several calls. |
| `to` | string | No | Last date, YYYY-MM-DD in UTC, inclusive; today when left out. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_supply_history",
  "count": 89,
  "platform": "crypto_market",
  "results": [
    {
      "circulating_pct": 67.86,
      "circulating_supply": 6785574605,
      "daily_supply_change": 0,
      "date": "2026-09-29T00:00:00+00:00",
      "market_cap_usd": 1378237572.93,
      "name": "Arbitrum",
      "platform": "crypto_market",
      "price_usd": 0.2031117405,
      "slug": "arbitrum",
      "symbol": "ARB",
      "total_supply": 10000000000,
      "volume_24h_usd": 315721193.94
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of daily records returned in the response. |
| `results[].date` | Timestamp marking the start of the UTC day. |
| `results[].symbol` | Ticker symbol of the evaluated token. |
| `results[].circulating_supply` | Number of tokens circulating on the specified date. |
| `results[].total_supply` | Current total token supply recorded today across all rows. |
| `results[].circulating_pct` | Percentage of total supply circulating on that date. |
| `results[].daily_supply_change` | Net change in circulating supply compared to the prior day. |
| `results[].market_cap_usd` | Token market capitalization in US dollars. |
| `results[].price_usd` | Token price in US dollars on that date. |
| `results[].volume_24h_usd` | Trading volume in US dollars over the 24-hour period. |

### Notes

- Date parameters must follow the YYYY-MM-DD UTC format.
- Date ranges spanning more than 400 days return a 422 error code.
- Unrecognized symbols or timeframes before tracking began return an empty results array.
- When several assets share the same symbol, the token with the highest market capitalization is returned.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-supply-history.json`](../../../catalog/models/crypto-market/token-supply-history.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-supply-history
