# Crypto Market Token Mindshare Rankings API: pricing, parameters and code examples

`crypto-market/mindshare-ranking` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fmindshare-ranking#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List crypto tokens ranked by community discussion volume over a 1-hour or 24-hour window. Filter by time interval and navigate through results using page tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fmindshare-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fmindshare-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/mindshare-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/mindshare-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/mindshare-ranking", {});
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
	result, err := c.Run(ctx, "crypto-market/mindshare-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/mindshare-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `interval` | string |  | Time window: 24h (default) or 1h.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns crypto tokens ordered by social discussion volume across the selected timeframe. Each response delivers up to 20 tokens along with mindshare scores, sentiment indicators, and basic market metrics. Requests accept an optional interval and a pagination token for subsequent pages.

### Use cases

- Track tokens experiencing rapid spikes in social discussions.
- Compare community sentiment scores against 24-hour price movements.
- Spot trending low-cap cryptocurrencies gaining community attention over a 1-hour window.
- Feed social discussion metrics into automated quantitative trading models.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/mindshare-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `interval` | string | No | Time window: 24h (default) or 1h. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "mindshare_ranking",
  "count": 20,
  "next_page_token": "pt1.onaLdolE04vl_uhCXqABKD6mMyQ3-osvqUH6ZZih0Wlr3ZiJ5-7qDRo86guvIjr508tofbOXDn1jH1g-7S5LnND1gb-F0_adHditBwQy-qQVdveVakPM2Fqcr8cFTMQhvB33s9f8IwwOJkeaFA5j9xgVv...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "crypto_market",
  "results": [
    {
      "change_24h_pct": 137.1319137502,
      "change_7d_pct": 158.803476749008,
      "collected_at": "2026-12-27T18:13:28+00:00",
      "market_cap_rank": 235,
      "market_cap_usd": 146527658.85137096,
      "mindshare_change_pct": 557.0359,
      "mindshare_score": 2445.3055,
      "name": "Magma Finance",
      "platform": "crypto_market",
      "price_usd": 0.4774832060329807,
      "rank": 1,
      "sentiment_score": 1.7012,
      "slug": "magma-finance",
      "symbol": "MAGMA",
      "token_id": "39121",
      "volume_24h_usd": 23806958.965624005
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Current position of the token in the mindshare ranking. |
| `results[].token_id` | Unique platform identifier for the token. |
| `results[].name` | Full display name of the cryptocurrency. |
| `results[].symbol` | Trading ticker symbol of the token. |
| `results[].mindshare_score` | Quantified measure of community discussion volume for the token. |
| `results[].mindshare_change_pct` | Percentage change in the mindshare score over the selected interval. |
| `results[].sentiment_score` | Numerical score measuring the tone of community discussions. |
| `results[].price_usd` | Current price of the token in US dollars. |
| `next_page_token` | Opaque string used in the page_token parameter to retrieve the next page. |

### Notes

- The interval parameter accepts '24h' (default) or '1h'.
- Each page yields 20 entries; supply next_page_token as page_token to fetch subsequent pages.
- Certain tokens do not include a mindshare_score.
- The last page of results contains no next_page_token value.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/mindshare-ranking.json`](../../../catalog/models/crypto-market/mindshare-ranking.json) · Store page: https://www.sandbase.ai/model/crypto-market/mindshare-ranking
