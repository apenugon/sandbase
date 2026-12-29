# CoinMarketCap Top Cryptocurrencies API: pricing, parameters and code examples

`coinmarketcap/listings` · data API · CoinMarketCap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coinmarketcap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coinmarketcap%2Flistings#inspect)

**Price:** variable (reference: $0.054) · **Modes:** sync

List the top cryptocurrencies ranked by CoinMarketCap with their current prices, market capitalization, and trading metrics. Accepts an optional limit parameter to control the number of returned assets.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.054**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coinmarketcap%2Flistings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coinmarketcap%2Flistings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinmarketcap/listings", "limit": 5}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinmarketcap/listings', {'limit': 5})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coinmarketcap/listings", {
  "limit": 5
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
	result, err := c.Run(ctx, "coinmarketcap/listings", sandbase.Params{
		"limit": 5,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coinmarketcap/listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Maximum number of results to return (1-25, default 25). You are billed per result returned, so a lower limit costs less. range 1–25 |

## Details

Returns a ranked list of leading cryptocurrencies from CoinMarketCap along with market metrics such as price, trading volume, supply, and percentage changes. The endpoint accepts a single numeric limit parameter to specify how many assets to retrieve. Each entry includes identifiers, all-time records, and timestamps for the latest quote.

### Use cases

- Displaying live cryptocurrency market overviews on financial dashboards.
- Tracking 24-hour trading volume and price fluctuations for market analytics.
- Comparing circulating and total supply across top digital assets.
- Monitoring market capitalization rankings for portfolio valuation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinmarketcap/listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 5}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Maximum number of results to return (1-25, default 25). You are billed per result returned, so a lower limit costs less. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "ath": 126198.06960343386,
        "atl": 0.04864654,
        "circulatingSupply": 20130567.91655096,
        "id": "1",
        "lastUpdated": "2026-12-27T04:43:02+00:00",
        "marketCap": 991477995247.7141,
        "marketPairCount": 12827,
        "name": "Bitcoin",
        "percentChange1h": 0.009843614275,
        "percentChange24h": 0.671747391371,
        "percentChange7d": 6.235301786265,
        "price": 49252.3608552812,
        "slug": "bitcoin",
        "symbol": "BTC",
        "totalSupply": 20130567.91655096,
        "volume24h": 12550052331.804893
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the query successfully returned data. |
| `data.items[].id` | Unique numeric identifier assigned to the cryptocurrency. |
| `data.items[].name` | Full name of the cryptocurrency asset. |
| `data.items[].symbol` | Ticker symbol used to represent the currency. |
| `data.items[].price` | Current trading price in USD. |
| `data.items[].marketCap` | Total market capitalization based on current price and circulating supply. |
| `data.items[].percentChange24h` | Percentage change in price over the previous 24 hours. |
| `data.items[].volume24h` | Total trading volume recorded across all pairs in the last 24 hours. |
| `data.items[].circulatingSupply` | Number of coins or tokens currently circulating in the market. |
| `data.items[].lastUpdated` | ISO 8601 timestamp representing the last time the asset metrics were refreshed. |

### Notes

- The limit parameter must be an integer between 1 and 25, defaulting to 25 if omitted.
- Cryptocurrency items are returned in order of market rank.
- Timestamps in lastUpdated use the ISO 8601 standard with UTC offset.

### Pricing

Billed at the data source's reported cost for the call, at most $0.054 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinmarketcap/listings.json`](../../../catalog/models/coinmarketcap/listings.json) · Store page: https://www.sandbase.ai/model/coinmarketcap/listings
