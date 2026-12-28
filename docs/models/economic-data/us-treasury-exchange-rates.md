# Economic Data US Treasury Exchange Rates API: pricing, parameters and code examples

`economic-data/us-treasury-exchange-rates` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-treasury-exchange-rates#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

Look up quarterly exchange rates reported by the US Treasury by country, currency name, or start date.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-treasury-exchange-rates#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-treasury-exchange-rates#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/us-treasury-exchange-rates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/us-treasury-exchange-rates', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/us-treasury-exchange-rates", {});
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
	result, err := c.Run(ctx, "economic-data/us-treasury-exchange-rates", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/us-treasury-exchange-rates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2026-01-31.  |
| `country_name` | string |  | Country name in English as the Treasury writes it, such as Japan or Euro Zone. Another spelling returns an empty result.  |
| `currency_name` | string |  | Currency name in English without the country, such as Yen, Euro or Peso. Another spelling returns an empty result.  |

## Details

This endpoint returns quarterly foreign exchange rates against the US dollar used by US government agencies for reporting. Users can filter records by country name, currency name, and start date, or pass an empty request to inspect the newest records. Results arrive in sets of 20 items ordered from newest to oldest.

### Use cases

- Convert foreign currency values to US dollars using official government quarterly benchmarks.
- Track historical foreign exchange rate trends for a specific country over time.
- Audit financial reports submitted to US federal agencies against official quarterly rates.
- Populate accounting systems with standardized exchange rates for international operations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/us-treasury-exchange-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country_name` | string | No | Country name in English as the Treasury writes it, such as Japan or Euro Zone. Another spelling returns an empty result. |
| `currency_name` | string | No | Currency name in English without the country, such as Yen, Euro or Peso. Another spelling returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2026-01-31. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_treasury_exchange_rates",
  "count": 20,
  "next_page_token": "pt1.gV0ntBhOzPrRbN2fmNb4bz1iXCzmG-2TLLTgZHuGRNh1QnAcrbZ_5RuLeIXOM_qtDH0HkscNlV9FHsi1zQwollt4p4IPtAReKB_PppGteNGOmMy3yW6QN8zpOtaGPQCIL9jCDMhvB18_EWHXJsV_1-64n...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: U.S. Department of the Treasury, Fiscal Data (https://fiscaldata.treasury.gov), Public Domain.",
      "collected_at": "2026-12-27T14:50:02+00:00",
      "country_name": "Afghanistan",
      "currency_name": "Afghani",
      "effective_date": "2026-09-30",
      "license": "US-Public-Domain",
      "platform": "economic_data",
      "rank": 1,
      "rate_per_usd": 65.15,
      "record_date": "2026-09-30",
      "source": "us_treasury",
      "total_count": 19154
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of exchange rate records returned in the current response. |
| `next_page_token` | Pagination token to provide in the subsequent request to fetch the next page of results. |
| `pagination.has_more` | Boolean flag indicating whether more pages of results remain. |
| `results[].country_name` | Name of the country associated with the currency. |
| `results[].currency_name` | Name of the foreign currency. |
| `results[].effective_date` | Date when the exchange rate takes effect, formatted as YYYY-MM-DD. |
| `results[].rate_per_usd` | Exchange rate expressed as units of foreign currency per one US dollar. |
| `results[].record_date` | Reporting date for the exchange rate record, formatted as YYYY-MM-DD. |

### Notes

- Country and currency names require exact English spellings as recorded by the Treasury, or the query returns an empty result set.
- Each page delivers up to 20 records; pass next_page_token into page_token to fetch subsequent pages until next_page_token is null.
- Filter records chronologically by formatting start_date as YYYY-MM-DD.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/us-treasury-exchange-rates.json`](../../../catalog/models/economic-data/us-treasury-exchange-rates.json) · Store page: https://www.sandbase.ai/model/economic-data/us-treasury-exchange-rates
