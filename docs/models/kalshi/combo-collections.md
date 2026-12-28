# Kalshi Combo Rule Sets API: pricing, parameters and code examples

`kalshi/combo-collections` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fcombo-collections#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List rule sets for Kalshi combos, including leg limits and eligible events. Supply an optional page token to browse multi-page results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcombo-collections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcombo-collections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/combo-collections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/combo-collections', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/combo-collections", {});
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
	result, err := c.Run(ctx, "kalshi/combo-collections", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/combo-collections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the rule sets that govern combo markets on Kalshi, specifying allowed event tickers and leg count requirements. Results contain up to 20 combo collections per page. Supply a page token to fetch subsequent pages.

### Use cases

- Determine which event tickers can be joined together in a single combo.
- Inspect minimum and maximum leg limits before assembling a combo order.
- Track expiration timestamps across active combo collections.
- Map series tickers to their corresponding combo collection definitions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/combo-collections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "combo_collections",
  "count": 20,
  "next_page_token": "pt1.nQifti4_g5mMxPOdFvyg15Fq7q2rl96rPh0uWHaBYXuLWaVZtIeQfSocjJivIDA5IMh53Upr-0UhTw16GIHCOPvA0PUrfe_t6b6ECSKx75MIQbgG3kgItN4h11JM5xYDKRjKl9XgjxXzPgtdfY6NDshUt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kalshi",
  "results": [
    {
      "close_at": "2027-11-03T15:00:00+00:00",
      "collection_ticker": "KXMVECROSSCATEGORY-2MISS-R",
      "description": "Choose game outcomes for a combo in which two legs may miss.",
      "max_legs": 8,
      "min_legs": 4,
      "platform": "kalshi",
      "rank": 1,
      "related_event_tickers": [
        "KXNFLGAME-26DEC27CLEBAL"
      ],
      "series_ticker": "KXMVECROSSCATEGORY-2MISS",
      "title": "Two-leg-miss combo"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of combo collections returned in the current page. |
| `next_page_token` | Pagination token to pass into the subsequent request for the next page of results. |
| `results[].collection_ticker` | Unique ticker symbol for the combo collection rule set. |
| `results[].series_ticker` | Ticker symbol of the parent series for this combo collection. |
| `results[].min_legs` | Minimum number of market legs required to form a combo under this rule set. |
| `results[].max_legs` | Maximum number of market legs allowed, omitted when no upper limit exists. |
| `results[].related_event_tickers[]` | Event ticker that can be selected as a leg within this combo. |
| `results[].close_at` | Timestamp indicating when the combo collection closes. |

### Notes

- Each page returns up to 20 collections.
- Omit page_token for the initial request, then pass back next_page_token to retrieve the next page.
- The max_legs property is omitted when a combo collection has no upper leg limit.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/combo-collections.json`](../../../catalog/models/kalshi/combo-collections.json) · Store page: https://www.sandbase.ai/model/kalshi/combo-collections
