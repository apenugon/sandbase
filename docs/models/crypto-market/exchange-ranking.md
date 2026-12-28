# Crypto Market Exchange Rankings API: pricing, parameters and code examples

`crypto-market/exchange-ranking` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fexchange-ranking#inspect)

**Price:** $0.018479 per run in this example (actual price may vary) · **Modes:** sync

List cryptocurrency exchanges ranked by score, 24-hour trading volume, or web traffic. Accepts an optional sort parameter and a page token for pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018479 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018479)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fexchange-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fexchange-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/exchange-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/exchange-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/exchange-ranking", {});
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
	result, err := c.Run(ctx, "crypto-market/exchange-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/exchange-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: score (default), volume_24h or traffic (website visits).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns ranked cryptocurrency exchanges with trading volume metrics, coin counts, pair counts, fees, and accepted fiat currencies. Requests can sort by score, 24-hour volume, or traffic metrics. Results return in pages of 20 exchanges using token-based pagination.

### Use cases

- Compare 24-hour trading volumes across global cryptocurrency exchanges.
- Identify trading platforms that support specific fiat currencies.
- Monitor weekly web visit counts and traffic scores across exchanges.
- Inspect maker and taker fee percentages across competing platforms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/exchange-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: score (default), volume_24h or traffic (website visits). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "exchange_ranking",
  "count": 20,
  "next_page_token": "pt1.E9YArMAX3pQbHi7hu3ir0PIHW8fg9W3qkXntZZeeJKfNadGC_jLWUNNPquMwdYKbe8l5GTUnQ2R_zFwo5cLpo28fz9v_PKQIbqRgK810Rj5obMfIrN3aPryzVqasrfzyd3u7CQ2w5aiwQYfL6o9KVhz0d...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "coin_count": 406,
      "collected_at": "2026-12-27T18:13:48+00:00",
      "exchange_id": "89",
      "exchange_score": 9.75,
      "fiat_currencies": [
        "USD"
      ],
      "liquidity_score": 823,
      "maker_fee_pct": 0,
      "market_pair_count": 500,
      "name": "Coinbase Exchange",
      "platform": "crypto_market",
      "rank": 1,
      "slug": "coinbase-exchange",
      "spot_volume_24h_usd": 642660609.3413312,
      "taker_fee_pct": 0,
      "traffic_score": 885.1117,
      "url": "https://coinmarketcap.com/exchanges/coinbase-exchange/",
      "volume_24h_usd": 642660609.3413312,
      "volume_30d_usd": 89976595980.53107,
      "volume_7d_usd": 9548183926.166496,
      "volume_change_24h_pct": -3.77891522,
      "weekly_visit_count": 4036876
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Numerical position of the exchange in the active ranking. |
| `results[].name` | Display name of the cryptocurrency exchange. |
| `results[].exchange_score` | Overall platform rating score assigned to the exchange. |
| `results[].volume_24h_usd` | Total trading volume in USD recorded over the last 24 hours. |
| `results[].coin_count` | Number of distinct cryptocurrencies listed on the exchange. |
| `results[].market_pair_count` | Total number of active trading pairs available on the exchange. |
| `results[].fiat_currencies[]` | Currency code for a fiat currency supported by the platform. |
| `results[].maker_fee_pct` | Standard maker fee percentage charged for trades. |
| `next_page_token` | Token to pass as page_token in the subsequent request to fetch the next batch of results. |

### Notes

- The sort parameter accepts score, volume_24h, or traffic, defaulting to score.
- Each request returns 20 records, covering approximately 980 exchanges in total.
- Pass next_page_token into page_token to request the next page; the final page contains no next_page_token.

### Pricing

$0.018479 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/exchange-ranking.json`](../../../catalog/models/crypto-market/exchange-ranking.json) · Store page: https://www.sandbase.ai/model/crypto-market/exchange-ranking
