# Economic Data US Treasury Auctions API: pricing, parameters and code examples

`economic-data/us-debt-auctions` · data API · Economic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/economic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=economic-data%2Fus-debt-auctions#inspect)

**Price:** $0.015354 per run in this example (actual price may vary) · **Modes:** sync

List US Treasury auction results including security terms, issue dates, maturity dates, and coupon rates, with optional filters for security type and start date.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015354 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015354)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-debt-auctions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=economic-data%2Fus-debt-auctions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "economic-data/us-debt-auctions"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('economic-data/us-debt-auctions', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("economic-data/us-debt-auctions", {});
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
	result, err := c.Run(ctx, "economic-data/us-debt-auctions", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/economic-data/us-debt-auctions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | Earliest issue date, such as 2026-01-31. Leave it out for all auctions.  |
| `security_type` | string |  | Kind of security: bill, note or bond. Leave it out for all.  |

## Details

This endpoint returns historical and recent US Treasury auction records sorted with the latest issue date first. Users can filter results by security type such as bill, note, or bond, or provide an earliest issue date. Each call returns up to 20 records and provides a token for cursor-based pagination.

### Use cases

- Track historical coupon rates across varying maturity terms for fixed-income analysis.
- Monitor recent Treasury bill, note, and bond issuance schedules and terms.
- Retrieve CUSIP identifiers and maturity dates for government debt instruments.
- Feed debt auction metrics into macroeconomic models and bond yield dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/economic-data/us-debt-auctions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `security_type` | string | No | Kind of security: bill, note or bond. Leave it out for all. |
| `start_date` | string | No | Earliest issue date, such as 2026-01-31. Leave it out for all auctions. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_debt_auctions",
  "count": 20,
  "next_page_token": "pt1.bdO4sqnn7qf1GzsiCF0ZeR2BoyZ-Cfhxoppf1G1lqxeBDZB3wuIcY3jwaOmpGSlBrwseRwpfPqsN8pxdGXLG3vR8_o7VQ18pA-vv_Nl6NhdNOPI-psni4FKorcoE7fAgUKx8FW7LEzHQxXmlmCLgSbNBk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "economic_data",
  "results": [
    {
      "attribution": "Source: U.S. Department of the Treasury, Fiscal Data (https://fiscaldata.treasury.gov), Public Domain.",
      "collected_at": "2026-12-27T14:50:00+00:00",
      "cusip": "91282CRR4",
      "issue_date": "2026-10-30",
      "license": "US-Public-Domain",
      "maturity_date": "2031-10-15",
      "platform": "economic_data",
      "rank": 1,
      "security_term": "5-Year",
      "security_type": "Note",
      "source": "us_treasury",
      "total_count": 11154
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of auction records returned in the current page. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of records. |
| `pagination.has_more` | Boolean flag indicating whether additional pages of auction records exist. |
| `results[].cusip` | The standard nine-character CUSIP identifier assigned to the Treasury security. |
| `results[].security_type` | The classification of the debt instrument, such as Bill, Note, or Bond. |
| `results[].security_term` | The duration of the security from issuance to maturity, such as 5-Year or 13-Week. |
| `results[].issue_date` | The date when the Treasury issued the security, in YYYY-MM-DD format. |
| `results[].maturity_date` | The date when the security reaches full maturity, in YYYY-MM-DD format. |
| `results[].coupon_rate_pct` | The annual interest rate percentage designated on the security, when applicable. |
| `results[].total_count` | The total count of auction records matching the query criteria across all pages. |

### Notes

- Omit all parameters to retrieve the most recent auctions across all security classifications.
- Set security_type to 'bill', 'note', or 'bond' to restrict results to a specific instrument type.
- Provide start_date in YYYY-MM-DD format to filter for auctions issued on or after that date.
- Pass next_page_token into page_token on subsequent requests with identical filters until next_page_token is null.

### Pricing

$0.015354 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/economic-data/us-debt-auctions.json`](../../../catalog/models/economic-data/us-debt-auctions.json) · Store page: https://www.sandbase.ai/model/economic-data/us-debt-auctions
