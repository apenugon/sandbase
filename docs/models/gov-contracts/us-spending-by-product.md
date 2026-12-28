# Government Contracts Spending by Product API: pricing, parameters and code examples

`gov-contracts/us-spending-by-product` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-spending-by-product#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List total federal contract spending aggregated and ranked by Product and Service Code for specified date ranges or keyword filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-product#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-spending-by-product#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-spending-by-product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-spending-by-product', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-spending-by-product", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-spending-by-product", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-spending-by-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search words such as software or cybersecurity, 3 to 100 characters. Optional.  |
| `end_date` | string |  | Last day, such as 2026-09-30. On its own it counts from 2007-10-01.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year.  |
| `award_category` | string |  | Kind of award: contracts (default) or idvs for framework agreements.  |

## Details

This endpoint returns total United States federal contract award amounts grouped by Product and Service Code. It accepts an optional keyword, date boundaries, and award category filters for standard contracts or framework agreements. Omitting dates defaults the spending totals to the current federal fiscal year.

### Use cases

- Identify the largest government procurement categories by funding for the current fiscal year.
- Track historical federal spending shifts across specialized categories such as healthcare or aerospace.
- Measure government demand for commercial software or hardware by querying relevant keywords.
- Compare total spending allocations between standard contracts and framework agreements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-spending-by-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_category` | string | No | Kind of award: contracts (default) or idvs for framework agreements. |
| `end_date` | string | No | Last day, such as 2026-09-30. On its own it counts from 2007-10-01. |
| `keyword` | string | No | Search words such as software or cybersecurity, 3 to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_spending_by_product",
  "count": 20,
  "next_page_token": "pt1.tmP7zoocgetkcMkvwWmK_8E7_qrUK1vhmbOJ8Oy_4HozdYWKJXdlP4HGZlrDSuSHyL5Zsdi1CXCxEsvTyxtB5Yh1TWzTYkli8i2rirD5GPwOkJbzRiqXqBZwfyaWmLwFpCynT8AbpF2b89ht0QtVomfeB...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "award_amount": 44948666746.08,
      "collected_at": "2026-12-27T14:52:01+00:00",
      "currency": "USD",
      "license": "US-Public-Domain",
      "period_end": "2026-12-31",
      "period_start": "2025-10-01",
      "platform": "gov_contracts",
      "psc_code": "Q201",
      "psc_name": "MEDICAL- MANAGED HEALTHCARE",
      "rank": 1,
      "source": "usaspending"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of product category records returned in the current response. |
| `next_page_token` | Opaque string token passed to fetch the following page of results. |
| `results[].rank` | Relative rank of the product category based on total spending within the period. |
| `results[].psc_code` | Standard Product and Service Code representing the contract category. |
| `results[].psc_name` | Official title and description of the Product and Service Code. |
| `results[].award_amount` | Total dollar value obligated for the product category during the period. |
| `results[].currency` | Currency code for the award amount, returned as USD. |
| `results[].period_start` | Earliest date included in the spending aggregation window. |
| `results[].period_end` | Latest date included in the spending aggregation window. |

### Notes

- Each page returns 20 records ranked by total award amount.
- To paginate, provide the next_page_token from the previous response as page_token while keeping other parameters unchanged.
- Dates must follow the YYYY-MM-DD format and cannot precede 2007-10-01.
- Keyword filters accept strings between 3 and 100 characters.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-spending-by-product.json`](../../../catalog/models/gov-contracts/us-spending-by-product.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-spending-by-product
