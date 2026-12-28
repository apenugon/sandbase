# Crypto Market Protocol Fee Rankings API: pricing, parameters and code examples

`crypto-market/defi-fees` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fdefi-fees#inspect)

**Price:** $0.035812 per run in this example (actual price may vary) · **Modes:** sync

List crypto protocols ranked by user fee generation over various time horizons, with optional category and keyword filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.035812 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.035812)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-fees#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fdefi-fees#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/defi-fees"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/defi-fees', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/defi-fees", {});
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
	result, err := c.Run(ctx, "crypto-market/defi-fees", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/defi-fees` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order by fees over fees_24h (default), fees_7d, fees_30d or fees_total.  |
| `keyword` | string |  | Part of the protocol's name, such as uniswap.  |
| `category` | string |  | Protocol category, such as Lending, Dexs or Derivatives; leave it out for all.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns ranking data and fee metrics for crypto protocols across 24-hour, 7-day, 30-day, 1-year, and all-time windows. Queries accept filters for specific protocol categories, name search keywords, and sort orders. Each response yields up to 20 records and provides a cursor for requesting subsequent records up to the top 500.

### Use cases

- Identify the highest fee-earning protocols across decentralized finance sectors.
- Monitor short-term versus long-term fee velocity using 24-hour and 30-day metrics.
- Compare fee generation between specific categories like decentralized exchanges and lending platforms.
- Search for specific protocols by name to assess their revenue rank and annual fee run rate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/defi-fees" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Protocol category, such as Lending, Dexs or Derivatives; leave it out for all. |
| `keyword` | string | No | Part of the protocol's name, such as uniswap. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order by fees over fees_24h (default), fees_7d, fees_30d or fees_total. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "defi_fees",
  "count": 20,
  "next_page_token": "pt1.ya_u7h6nVF6CEqRD5EwhLEWkm4p8RO1kS6xeAzqefusftpMqbCZNf3fjbYJxkhMxNfUbajv5AZuxPOpm06PnetUTw5q0fhQYWwI43rLqWUIe1mXSSFDEggwveaRny9AikQ_CiUYK-Ip6314Bl9f5y6ubT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "annualized_fees_usd": 5986221439,
      "category": "Stablecoin Issuer",
      "change_30d_pct": -0.81,
      "collected_at": "2026-12-27T18:13:32+00:00",
      "fees_1y_usd": 5986221439,
      "fees_24h_usd": 16882183,
      "fees_30d_usd": 507490568,
      "fees_7d_usd": 118080334,
      "fees_total_usd": 21297426840,
      "name": "Tether",
      "platform": "crypto_market",
      "protocol_id": "5009",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Position of the protocol in the fee rankings for the selected sort criteria. |
| `results[].name` | Display name of the protocol. |
| `results[].category` | Operational category of the protocol, such as Stablecoin Issuer or Prediction Market. |
| `results[].protocol_id` | Unique platform identifier for the protocol. |
| `results[].fees_24h_usd` | Total fees generated over the previous 24 hours in US dollars. |
| `results[].fees_7d_usd` | Total fees generated over the previous 7 days in US dollars. |
| `results[].fees_30d_usd` | Total fees generated over the previous 30 days in US dollars. |
| `results[].fees_total_usd` | Cumulative fees generated over the lifetime of the protocol in US dollars. |
| `results[].annualized_fees_usd` | Projected annual fees in US dollars based on recent run rates. |
| `next_page_token` | Pagination cursor string to provide in the page_token parameter of the following call. |

### Notes

- Omit page_token on the initial request, then pass next_page_token into page_token using the same category and keyword values for subsequent pages.
- Valid sort values are fees_24h, fees_7d, fees_30d, and fees_total; fees_24h applies if unspecified.
- Results return up to 20 records per page, indexing up to 500 protocols in total.

### Pricing

$0.035812 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/defi-fees.json`](../../../catalog/models/crypto-market/defi-fees.json) · Store page: https://www.sandbase.ai/model/crypto-market/defi-fees
