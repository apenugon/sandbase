# Crypto Market Stablecoin Circulation Data API: pricing, parameters and code examples

`crypto-market/stablecoins` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fstablecoins#inspect)

**Price:** $0.010854 per run in this example (actual price may vary) · **Modes:** sync

List stablecoins ranked by circulating supply along with peg mechanisms, current prices, and historical circulation figures. Filter entries using name keywords or peg currency types.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010854 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010854)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fstablecoins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fstablecoins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/stablecoins"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/stablecoins', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/stablecoins", {});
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
	result, err := c.Run(ctx, "crypto-market/stablecoins", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/stablecoins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Part of the stablecoin's name or symbol, such as USDT.  |
| `peg_type` | string |  | Peg of the stablecoin, such as peggedUSD or peggedEUR; leave it out for all.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint lists stablecoins ranked by total circulation in USD, detailing prices, peg types, and supply metrics from the past day, week, and month. Requests can be filtered by asset name, symbol, or currency peg type. Data is returned in pages of 20 tokens using cursor-based pagination.

### Use cases

- Track daily and weekly supply expansion or contraction across major dollar-pegged assets.
- Categorize stablecoins by backing structure to analyze fiat-backed versus crypto-backed reserves.
- Identify which stablecoins have the widest multi-chain footprint by comparing chain counts.
- Filter for non-dollar assets like euro-pegged tokens to assess alternative stablecoin adoption.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/stablecoins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Part of the stablecoin's name or symbol, such as USDT. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `peg_type` | string | No | Peg of the stablecoin, such as peggedUSD or peggedEUR; leave it out for all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "stablecoins",
  "count": 20,
  "next_page_token": "pt1.TfC0uwAXKBsbJvkG9AzQK6x-slDWITlrGfRILP8lyqDTC5lndAVpc7wEX0PLrq1sILB_fLpZaLRGxI6XRAE6Ma31K4NhqRaDbNW9Ozo5uiZ2Yu-mgO0WHqto7u6A8Odx2vycu_maZ105D9yl3CY0Yb0V1...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "chain_count": 131,
      "change_24h_pct": -0.0248,
      "change_7d_pct": -0.3953,
      "circulating_usd": 169335541402.40048,
      "coingecko_id": "tether",
      "collected_at": "2026-12-27T18:13:29+00:00",
      "name": "Tether",
      "peg_mechanism": "fiat-backed",
      "peg_type": "peggedUSD",
      "platform": "crypto_market",
      "previous_day_usd": 169377508122.7444,
      "previous_month_usd": 173636577433.531,
      "previous_week_usd": 170007520959.76834,
      "price_usd": 0.99921,
      "rank": 1,
      "symbol": "USDT",
      "token_id": "1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Full name of the stablecoin. |
| `results[].symbol` | Ticker symbol of the stablecoin. |
| `results[].circulating_usd` | Current amount of the stablecoin in circulation expressed in USD. |
| `results[].price_usd` | Current unit price of the stablecoin in USD. |
| `results[].peg_mechanism` | Reserve backing method, such as fiat-backed or crypto-backed. |
| `results[].peg_type` | Target peg currency classification, such as peggedUSD or peggedEUR. |
| `results[].chain_count` | Number of blockchain networks on which the stablecoin operates. |
| `results[].change_24h_pct` | Percentage change in circulating supply over the last 24 hours. |
| `next_page_token` | Pagination token required to access the subsequent page of results. |

### Notes

- Each request returns up to 20 stablecoins per page.
- Omit page_token for the first page, then pass back next_page_token with identical filters to retrieve subsequent pages.
- The final page of results contains no next_page_token field.
- Filter by specific peg currencies using peg_type values like peggedUSD or peggedEUR, or omit the parameter to list all.

### Pricing

$0.010854 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/stablecoins.json`](../../../catalog/models/crypto-market/stablecoins.json) · Store page: https://www.sandbase.ai/model/crypto-market/stablecoins
