# Yahoo Finance Trending Screeners API: pricing, parameters and code examples

`yahoo-finance/trending` · data API · Yahoo Finance · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/yahoo-finance.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=yahoo-finance%2Ftrending#inspect)

**Price:** $0.002084–$0.04168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List trending financial assets from Yahoo Finance using curated screener categories like top gainers, most active stocks, cryptocurrencies, and mutual funds.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=200 | 0.04168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=yahoo-finance%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-finance/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-finance/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("yahoo-finance/trending", {});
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
	result, err := c.Run(ctx, "yahoo-finance/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/yahoo-finance/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. default `10`; range 1–200 |
| `screener` | string |  | Specifies the uppercase preset list key for the Yahoo Finance trending action. Supported equity screeners include DAY_GAINERS (default), DAY_LOSERS, MOST_ACTIVES, MOST_SHORTED_STOCKS, UNDERVALUED_GROWTH_STOCKS,…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns ranked lists of market assets based on preset Yahoo Finance screeners. Callers can filter by asset type and screener strategy, configure row limits, and page through results using token-based pagination.

### Use cases

- Track daily top stock gainers and losers across major exchanges.
- Monitor high-volume cryptocurrencies to detect market shifts.
- Review recently funded and high-valuation private companies.
- Identify active mutual funds and portfolio anchors for asset allocation analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-finance/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `screener` | string | No | Specifies the uppercase preset list key for the Yahoo Finance trending action. Supported equity screeners include DAY_GAINERS (default), DAY_LOSERS, MOST_ACTIVES, MOST_SHORTED_STOCKS, UNDERVALUED_GROWTH_STOCKS, GROWTH_TECHNOLOGY_STOCKS, AGGRESSIVE_SMALL_CAPS, and SMALL_CAP_GAINERS; crypto lists include ALL_CRYPTOCURRENCIES_US, DAY_GAINERS_CRYPTOCURRENCIES, DAY_LOSERS_CRYPTOCURRENCIES, and MOST_ACTIVES_CRYPTOCURRENCIES; private company lists include HIGHEST_VALUATION_PRIVATE_COMPANY, WEEK_GAINERS_PRIVATE_COMPANY, RECENTLY_FUNDED_PRIVATE_COMPANY, and MOST_FUNDED_PRIVATE_COMPANY; fund lists include TOP_MUTUAL_FUNDS, DAY_GAINERS_MUTUAL_FUNDS, PORTFOLIO_ANCHORS, SOLID_LARGE_GROWTH_FUNDS, SOLID_MIDCAP_GROWTH_FUNDS, CONSERVATIVE_FOREIGN_FUNDS, and HIGH_YIELD_BOND. Category availability does not guarantee current data or constitute financial advice. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 10,
  "next_page_token": "pt1.H5B0ftVl6ju51yHx7-clXpq5k0-MvQebmfamOcxEBXGtfT67DHG_OIPhjauNMknqubEeyELmPlzft6c2GPasC7JKHbtbKdMGcPxRCte3ekLG3gc22PUh7JeG6TT_neF4d6wWcYUbdV0tYYbxPZT2GQgqW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "yahoo_finance",
  "results": [
    {
      "change": 3.3200006,
      "change_percent": 22.833567,
      "currency": "USD",
      "exchange": "NasdaqGM",
      "fifty_two_week_range": "5.14 - 19.69",
      "id": "AGLT",
      "market_cap": 4323725312,
      "name": "Agility Robotics, Inc.",
      "platform": "yahoo_finance",
      "price": 17.86,
      "symbol": "AGLT",
      "volume": 12982400
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].symbol` | Ticker symbol representing the asset on its primary exchange. |
| `results[].name` | Full name of the company, cryptocurrency, or fund. |
| `results[].price` | Current traded price in the specified currency. |
| `results[].change` | Absolute price change during the current trading session. |
| `results[].change_percent` | Percentage price change during the current trading session. |
| `results[].market_cap` | Total market capitalization of the asset. |
| `results[].volume` | Total number of units or shares traded during the current session. |
| `results[].fifty_two_week_range` | Lowest and highest trading prices recorded over the preceding 52 weeks. |
| `next_page_token` | Token used in the subsequent request to retrieve the next page of results. |

### Notes

- The screener parameter accepts predefined uppercase keys covering equities, cryptocurrencies, private companies, and mutual funds.
- Page tokens remain valid for 24 hours, and the final page omits the next_page_token field.
- The limit parameter controls row counts between 1 and 200, defaulting to 10.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-finance/trending.json`](../../../catalog/models/yahoo-finance/trending.json) · Store page: https://www.sandbase.ai/model/yahoo-finance/trending
