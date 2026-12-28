# Crypto Market Trending Tokens API: pricing, parameters and code examples

`crypto-market/trending-tokens` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftrending-tokens#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List trending cryptocurrency tokens by search popularity, 24-hour gainers, or 24-hour losers using the list_type parameter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftrending-tokens#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftrending-tokens#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/trending-tokens"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/trending-tokens', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/trending-tokens", {});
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
	result, err := c.Run(ctx, "crypto-market/trending-tokens", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/trending-tokens` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `list_type` | string |  | Which list: search (default, most searched), gainers or losers over 24 hours.  |

## Details

This endpoint returns cryptocurrency market data for trending tokens based on search volume or 24-hour performance. Users can select whether to retrieve the most searched tokens, top gainers, or top losers. Each entry includes current prices, trading volumes, market capitalization, and percentage changes across multiple timeframes.

### Use cases

- Identify sudden price spikes and top-performing assets over the past 24 hours.
- Monitor which tokens attract the highest user search volume in real time.
- Track sharp market declines to evaluate oversold conditions or risk exposure.
- Display live ranking widgets for trending cryptocurrencies on financial dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/trending-tokens" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `list_type` | string | No | Which list: search (default, most searched), gainers or losers over 24 hours. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_tokens",
  "count": 10,
  "platform": "crypto_market",
  "results": [
    {
      "change_24h_pct": 136.475482002461,
      "change_30d_pct": 86.44527670105,
      "change_7d_pct": 158.08705348958,
      "collected_at": "2026-12-27T18:13:27+00:00",
      "is_active": true,
      "market_cap_rank": 235,
      "market_cap_usd": 146122039.0186343,
      "name": "Magma Finance",
      "platform": "crypto_market",
      "price_usd": 0.47616143061062094,
      "rank": 1,
      "slug": "magma-finance",
      "symbol": "MAGMA",
      "token_id": "39121",
      "updated_at": "2026-12-27T18:13:17+00:00",
      "url": "https://coinmarketcap.com/currencies/magma-finance/",
      "volume_24h_usd": 23807091.321966954
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of token records returned in the response. |
| `results[].rank` | The position of the token within the selected trending category. |
| `results[].name` | The full name of the cryptocurrency token. |
| `results[].symbol` | The trading ticker symbol representing the token. |
| `results[].price_usd` | The current price of the token in US dollars. |
| `results[].market_cap_usd` | The total market valuation of the circulating token supply in US dollars. |
| `results[].volume_24h_usd` | The total dollar volume traded for the token over the previous 24 hours. |
| `results[].change_24h_pct` | The percentage price variation recorded over the last 24 hours. |

### Notes

- The list_type parameter accepts 'search', 'gainers', or 'losers', and defaults to 'search' when omitted.
- Each call yields up to 30 token entries.
- Percentage price changes are supplied across 24-hour, 7-day, and 30-day intervals.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/trending-tokens.json`](../../../catalog/models/crypto-market/trending-tokens.json) · Store page: https://www.sandbase.ai/model/crypto-market/trending-tokens
