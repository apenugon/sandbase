# Economic Data US Debt Interest Rates API: pricing, parameters and code examples

`economic-data/us-debt-interest-rates` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-debt-interest-rates#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List average monthly interest rates on outstanding US Treasury securities filtered by security type and start date.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-debt-interest-rates#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-debt-interest-rates#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/us-debt-interest-rates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/us-debt-interest-rates', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/us-debt-interest-rates", {});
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
	result, err := c.Run(ctx, "economic-data/us-debt-interest-rates", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/us-debt-interest-rates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2026-01-31.  |
| `security_name` | string |  | One type of Treasury security by its official name, such as Treasury Bills, Treasury Notes, Treasury Bonds or Total Interest-bearing Debt. Leave it out for all types.  |

## Details

This endpoint returns month-end average interest rates for various types of US Treasury securities, sorted with the newest records first. Users can query all securities or filter by a specific security name and start date. Responses deliver up to 20 records per page along with pagination indicators.

### Use cases

- Track historical fluctuations in borrowing rates across US government debt instruments.
- Compare month-end average yields between Treasury Bills, Treasury Notes, and Treasury Bonds.
- Feed monthly interest rate metrics into macroeconomic and fiscal analysis models.
- Audit historical federal debt servicing rates for financial reporting.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/us-debt-interest-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `security_name` | string | No | One type of Treasury security by its official name, such as Treasury Bills, Treasury Notes, Treasury Bonds or Total Interest-bearing Debt. Leave it out for all types. |
| `start_date` | string | No | First day, such as 2026-01-31. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_debt_interest_rates",
  "count": 20,
  "next_page_token": "pt1.raIGPBwnauaOTTgHVSq97OTfGtII0DPkxBXUWIeufSBOtxp2iLfeoMJkrUqnkboEyHL8yk9OJLoVWrT358wrxUtecr4-N-Iu7r_HKmlAu34jyK5FqlXS9XnPraJ_7ahUqC-0M1znIemlxLbYzKD_wsSIf...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: U.S. Department of the Treasury, Fiscal Data (https://fiscaldata.treasury.gov), Public Domain.",
      "avg_interest_rate_pct": 4.101,
      "collected_at": "2026-12-27T14:49:57+00:00",
      "fiscal_year": "2027",
      "license": "US-Public-Domain",
      "platform": "economic_data",
      "rank": 1,
      "record_date": "2026-11-30",
      "security_class": "Marketable",
      "security_name": "Treasury Bills",
      "source": "us_treasury",
      "total_count": 5057
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].record_date` | The month-end date for the recorded interest rate. |
| `results[].security_name` | The official name of the Treasury security category. |
| `results[].security_class` | The classification of the security, such as Marketable. |
| `results[].avg_interest_rate_pct` | The average interest rate percentage on the outstanding security balance. |
| `results[].fiscal_year` | The federal fiscal year associated with the record date. |
| `results[].total_count` | The total number of records matching the query across all pages. |
| `next_page_token` | Token to pass into the page_token field of the next request to fetch the subsequent page. |
| `pagination.has_more` | Boolean indicator showing if more records exist beyond the current page. |

### Notes

- Input dates for start_date must follow the YYYY-MM-DD format.
- Omitting security_name returns data for all available Treasury security types.
- Each page returns up to 20 rows ordered from newest to oldest.
- Pass next_page_token directly into page_token on the next request without altering any other parameters.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/us-debt-interest-rates.json`](../../../catalog/models/economic-data/us-debt-interest-rates.json) · Store page: https://www.sandbase.ai/model/economic-data/us-debt-interest-rates
