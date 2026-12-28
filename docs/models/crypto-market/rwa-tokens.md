# Crypto Market Real-World Asset Tokens API: pricing, parameters and code examples

`crypto-market/rwa-tokens` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Frwa-tokens#inspect)

**Price:** $0.012063 per run in this example (actual price may vary) · **Modes:** sync

List tokens representing real-world assets ordered by market capitalization, including price, valuation metrics, and classification tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Frwa-tokens#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Frwa-tokens#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/rwa-tokens"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/rwa-tokens', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/rwa-tokens", {});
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
	result, err := c.Run(ctx, "crypto-market/rwa-tokens", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/rwa-tokens` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

Retrieve market performance metrics for real-world asset tokens such as tokenized commodities and securities. The endpoint returns 20 records per page sorted by market capitalization, displaying volume, price changes, and circulating supply. A page token from a previous response is required to advance through paginated results.

### Use cases

- Track price performance and 24-hour trading volume for tokenized gold and commodities.
- Monitor circulating supply and fully diluted valuations for tokenized equities.
- Categorize asset-backed tokens across various blockchain ecosystems using assigned tags.
- Feed market capitalization rankings for real-world assets into financial dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/rwa-tokens" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "rwa_tokens",
  "count": 20,
  "next_page_token": "pt1.7TqUVYHHxoXN2_yrF38Qo1p7tgHe_31G7V0LAEZHnmSsUXtKjhy2nnDOJXrsqEnol2tnv0F4Y1YQwT5AOD8DRqWjcAMuRzowxgmfPRhCnXplOw5n2rQ9a_JvirCHyunB6Ra19100H9sDJErk0wddWABh4...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "change_24h_pct": 0.107835823853,
      "change_7d_pct": -0.297101628473,
      "circulating_supply": 749423.564532,
      "collected_at": "2026-12-27T18:13:29+00:00",
      "fdv_usd": 3001279304.66,
      "market_cap_rank": 25,
      "market_cap_usd": 2718372624.7797394,
      "name": "Tether Gold",
      "pair_count": 514,
      "platform": "crypto_market",
      "price_usd": 3627.2846937730183,
      "rank": 1,
      "slug": "tether-gold",
      "symbol": "XAUt",
      "tags": [
        "ethereum-ecosystem"
      ],
      "token_id": "5176",
      "tvl_usd": 3032831489,
      "volume_24h_usd": 42173864.2422755
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Full display name of the token. |
| `results[].symbol` | Trading ticker symbol for the token. |
| `results[].price_usd` | Current market price in US dollars. |
| `results[].market_cap_usd` | Total market capitalization in US dollars. |
| `results[].fdv_usd` | Fully diluted valuation in US dollars. |
| `results[].volume_24h_usd` | Total trading volume recorded over the trailing 24 hours in US dollars. |
| `results[].tags[]` | Classification tag identifying the token type or associated blockchain ecosystem. |
| `next_page_token` | Pagination token required to retrieve the subsequent set of records. |

### Notes

- Omit page_token on the initial request to start from the top of the rankings.
- Provide the exact next_page_token string from the previous response to request the subsequent page.
- Each page contains up to 20 token entries.
- The final page of results will not contain a next_page_token value.

### Pricing

$0.012063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/rwa-tokens.json`](../../../catalog/models/crypto-market/rwa-tokens.json) · Store page: https://www.sandbase.ai/model/crypto-market/rwa-tokens
