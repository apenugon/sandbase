# Economic Data US Federal Debt API: pricing, parameters and code examples

`economic-data/us-debt` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-debt#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Get daily US federal debt totals and breakdowns by business day since April 1993. Filter records using optional start and end date parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-debt#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-debt#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/us-debt"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/us-debt', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/us-debt", {});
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
	result, err := c.Run(ctx, "economic-data/us-debt", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/us-debt` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `end_date` | string |  | Last day, such as 2026-01-31. Leave it out to go up to the latest.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2026-01-31, from 1993-04-01 on.  |

## Details

This endpoint returns historical US federal debt records by business day, sorted from newest to oldest with 20 items per page. Each entry details total public debt, debt held by the public, and intragovernmental holdings in US dollars. Inputs include optional start and end dates formatted as YYYY-MM-DD, plus an optional page token for pagination.

### Use cases

- Track daily shifts in total US public debt over specific fiscal quarters.
- Compare debt held by the public against intragovernmental holdings across multi-year periods.
- Feed historical federal debt time-series metrics into macroeconomic forecasting models.
- Display daily national debt statistics on financial monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/us-debt" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_date` | string | No | Last day, such as 2026-01-31. Leave it out to go up to the latest. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2026-01-31, from 1993-04-01 on. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_debt",
  "count": 20,
  "next_page_token": "pt1.oKzU_XpeoHxD_fFGQYp2aOqw8bj2V6j6gnTllvMzDcNRM5qP8QC6hCx6wYYJjnV5BSiVlOL6M1V3NvQ5ZtyVVNUj6IgPMOzqbpzioq3DwGNopw-zdrzzNyT3_izra1eBAi1Do1uszvXVHkjQV97ZoCWGA...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: U.S. Department of the Treasury, Fiscal Data (https://fiscaldata.treasury.gov), Public Domain.",
      "collected_at": "2026-12-27T14:49:54+00:00",
      "debt_held_public_usd": 33053726903343.55,
      "fiscal_quarter": "1",
      "fiscal_year": "2027",
      "intragov_holdings_usd": 7780207632739.32,
      "license": "US-Public-Domain",
      "platform": "economic_data",
      "rank": 1,
      "record_date": "2026-12-23",
      "source": "us_treasury",
      "total_count": 8461,
      "total_public_debt_usd": 40833934536082.87
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].record_date` | The business day date for the debt measurement in YYYY-MM-DD format. |
| `results[].total_public_debt_usd` | Total federal public debt amount in US dollars on the record date. |
| `results[].debt_held_public_usd` | Total debt held by the public in US dollars on the record date. |
| `results[].intragov_holdings_usd` | Total intragovernmental holdings in US dollars on the record date. |
| `results[].fiscal_year` | The federal fiscal year associated with the record date. |
| `results[].fiscal_quarter` | The fiscal quarter corresponding to the record date. |
| `next_page_token` | Token passed into page_token to retrieve the subsequent page of records. |
| `pagination.has_more` | Boolean indicating whether further pages of results remain. |

### Notes

- Dates accept YYYY-MM-DD formatting, with start_date supported from 1993-04-01 onward.
- Responses contain up to 20 records per page, ordered from newest to oldest.
- To load subsequent pages, pass next_page_token back into page_token with all other parameters unchanged.
- The final page of results does not include a next_page_token.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/us-debt.json`](../../../catalog/models/economic-data/us-debt.json) · Store page: https://www.sandbase.ai/model/economic-data/us-debt
