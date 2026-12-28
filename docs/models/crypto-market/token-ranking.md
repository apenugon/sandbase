# Crypto Market Token Rankings API: pricing, parameters and code examples

`crypto-market/token-ranking` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-ranking#inspect)

**Price:** $0.014395–$0.071975 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List ranked cryptocurrency tokens sorted by market capitalization, trading volume, or price change. Filter results by specific sectors such as DeFi, Layer 1, AI, or Meme coins.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.014395 |
| limit=20 | 0.014395 |
| limit=100 | 0.071975 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-ranking", {});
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
	result, err := c.Run(ctx, "crypto-market/token-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order of token_ranking: market_cap (default), change_24h (ranked within the top 250 by market cap) or volume_24h.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `category` | string |  | Limit token_ranking to one category: MEME, AI, AI_AGENTS, L1, L2, DEFI, GAMING, STABLECOIN, RWA, DEPIN, SOL_ECO, BASE_ECO or LST.  |

## Details

This endpoint returns ranked cryptocurrency market data including price, 24-hour volume, and market capitalization. Callers can customize results by selecting an asset category, sorting criteria, and result limit. If no parameters are provided, it outputs the top tokens ordered by market capitalization.

### Use cases

- Display top-performing tokens within specific sectors like Layer 1 blockchains or Meme coins.
- Track 24-hour trading volume leaders across the broader cryptocurrency market.
- Identify top price movers among the top 250 assets by market cap.
- Populate market overview dashboards with current asset valuations and ranks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Limit token_ranking to one category: MEME, AI, AI_AGENTS, L1, L2, DEFI, GAMING, STABLECOIN, RWA, DEPIN, SOL_ECO, BASE_ECO or LST. |
| `sort` | string | No | Order of token_ranking: market_cap (default), change_24h (ranked within the top 250 by market cap) or volume_24h. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_ranking",
  "count": 20,
  "platform": "crypto_market",
  "results": [
    {
      "ath_at": "2025-10-06T18:58:00+00:00",
      "ath_usd": 126077.50026839285,
      "change_24h_pct": 1.21,
      "market_cap_usd": 1009576664603,
      "name": "Bitcoin",
      "platform": "crypto_market",
      "price_usd": 50177.95367540315,
      "rank": 1,
      "symbol": "BTC",
      "volume_24h_usd": 9504947663
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of token records returned in the response. |
| `results[].rank` | Numerical position of the token based on the active sort order. |
| `results[].name` | Common name of the cryptocurrency token. |
| `results[].symbol` | Trading ticker symbol representing the token. |
| `results[].price_usd` | Current trading price of the token in US dollars. |
| `results[].market_cap_usd` | Total market capitalization of the token in US dollars. |
| `results[].volume_24h_usd` | Total trading volume recorded over the trailing 24 hours in US dollars. |
| `results[].change_24h_pct` | Percentage price movement observed over the last 24 hours. |
| `results[].ath_usd` | Highest recorded price for the token in US dollars. |
| `results[].ath_at` | ISO 8601 timestamp representing when the all-time high price occurred. |

### Notes

- The limit parameter accepts an integer between 1 and 100, with a default value of 20.
- Sorting by change_24h only evaluates tokens ranked within the top 250 by market capitalization.
- Attributes such as ath_usd and ath_at may be omitted if historical records are unavailable for an asset.
- Category filtering is restricted to predefined options including MEME, AI, L1, L2, DEFI, GAMING, STABLECOIN, and RWA.

### Pricing

$0.014395 per block of 20 rows: the default 20 rows cost $0.014395, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-ranking.json`](../../../catalog/models/crypto-market/token-ranking.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-ranking
