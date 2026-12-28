# Crypto Market Daily Token Price History API: pricing, parameters and code examples

`crypto-market/token-history` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftoken-history#inspect)

**Price:** $0.005105 per run in this example (actual price may vary) · **Modes:** sync

Retrieve daily open, high, low, and close prices, trading volume, and market capitalization for a specific cryptocurrency token slug.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005105 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005105)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftoken-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/token-history", "slug": "bitcoin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/token-history', {'slug': 'bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/token-history", {
  "slug": "bitcoin"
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
	result, err := c.Run(ctx, "crypto-market/token-history", sandbase.Params{
		"slug": "bitcoin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/token-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Last day as YYYY-MM-DD (UTC). Use it together with from, at most 365 days apart.  |
| `days` | integer |  | How many days to go back from today, 1 to 90; the default is 30.  |
| `from` | string |  | First day as YYYY-MM-DD (UTC). Use it together with to instead of days.  |
| `slug` | string | yes | Short name of the token in lower case with hyphens, such as bitcoin or near-protocol.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns daily historical trading metrics for a given cryptocurrency token slug, including open, high, low, close values, and volume. You provide the token slug along with either a count of past days or a specific UTC date range. The resulting metrics represent exchange-wide averages denominated in US dollars.

### Use cases

- Plot historical candlestick charts for specific crypto assets over selected date intervals.
- Calculate trailing daily volatility and trading volume trends for financial risk modeling.
- Track market capitalization and circulating supply shifts over historical quarters.
- Backtest quantitative crypto trading strategies against aggregate daily open, high, low, and close figures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/token-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"slug": "bitcoin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `slug` | string | Yes | Short name of the token in lower case with hyphens, such as bitcoin or near-protocol. |
| `days` | integer | No | How many days to go back from today, 1 to 90; the default is 30. |
| `from` | string | No | First day as YYYY-MM-DD (UTC). Use it together with to instead of days. |
| `to` | string | No | Last day as YYYY-MM-DD (UTC). Use it together with from, at most 365 days apart. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "token_history",
  "count": 30,
  "platform": "crypto_market",
  "results": [
    {
      "circulating_supply": 20117925,
      "close_usd": 59866.3704764017,
      "closed_at": "2026-11-27T23:59:59+00:00",
      "collected_at": "2026-12-27T18:13:26+00:00",
      "date": "2026-11-27",
      "high_usd": 62104.9008082903,
      "low_usd": 58759.4699841468,
      "market_cap_usd": 1204282478720.42,
      "open_usd": 60494.7098993974,
      "platform": "crypto_market",
      "started_at": "2026-11-27T00:00:00+00:00",
      "volume_usd": 32034442368.78
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of daily records returned in the response. |
| `results[].date` | The calendar date for the trading day in YYYY-MM-DD format. |
| `results[].open_usd` | The opening price in US dollars at the start of the day. |
| `results[].high_usd` | The highest price reached in US dollars during the day. |
| `results[].low_usd` | The lowest price reached in US dollars during the day. |
| `results[].close_usd` | The closing price in US dollars at the end of the day. |
| `results[].volume_usd` | The aggregate trading volume across exchanges in US dollars for the day. |
| `results[].market_cap_usd` | The estimated token market capitalization in US dollars on that day. |
| `results[].circulating_supply` | The circulating supply of tokens recorded for that day. |

### Notes

- Provide either `days` (between 1 and 90, defaulting to 30) or a UTC date window using `from` and `to` spaced at most 365 days apart.
- Token slugs must be lowercase with hyphens, such as `bitcoin` or `near-protocol`.
- Supplying an unrecognized slug returns an empty `results` list.
- The optional `limit` parameter caps the maximum number of items returned in the response.

### Pricing

$0.005105 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/token-history.json`](../../../catalog/models/crypto-market/token-history.json) · Store page: https://www.sandbase.ai/model/crypto-market/token-history
