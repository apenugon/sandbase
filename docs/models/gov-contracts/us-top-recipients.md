# Government Contracts Top US Contractors API: pricing, parameters and code examples

`gov-contracts/us-top-recipients` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-top-recipients#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List companies and institutions ranked by total federal award amounts for a chosen date range and award category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-top-recipients#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-top-recipients#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-top-recipients"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-top-recipients', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-top-recipients", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-top-recipients", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-top-recipients` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search words such as software or cybersecurity, 3 to 100 characters. Optional.  |
| `end_date` | string |  | Last day, such as 2026-09-30. On its own it counts from 2007-10-01.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year.  |
| `award_category` | string |  | Kind of award: contracts (default), idvs for framework agreements, grants, loans or other for direct payments and the rest.  |

## Details

This endpoint returns entities ranked by total US federal dollars awarded to them. It accepts optional date boundaries, keyword search terms, and award classifications. When date parameters are omitted, the response defaults to figures from the current federal fiscal year.

### Use cases

- Identify the largest commercial vendors receiving federal contract obligations.
- Track top grant recipients across universities and research institutions.
- Analyze vendor market share within specific fields such as cybersecurity or software.
- Compare federal spending totals across different award categories like contracts and loans.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-top-recipients" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `award_category` | string | No | Kind of award: contracts (default), idvs for framework agreements, grants, loans or other for direct payments and the rest. |
| `end_date` | string | No | Last day, such as 2026-09-30. On its own it counts from 2007-10-01. |
| `keyword` | string | No | Search words such as software or cybersecurity, 3 to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First day, such as 2025-10-01, no earlier than 2007-10-01. Without either date you get the current federal fiscal year. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_top_recipients",
  "count": 20,
  "next_page_token": "pt1.oNMG7c_OBCFW2PBC_x85tF2gYue-w1FBDiN5w4VfLJkp65WJzkuSUKe63jldULCBPscydx41gvIs2NylZsqX-EzeFABzWpVnoqAgYZ6nUgwOcF4JJZ_zzPQ9gNT5W2497pThgtZGxHpN5qN9xWLrlatSU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Public domain U.S. federal award data from USAspending.gov (https://api.usaspending.gov).",
      "award_amount": 27309376004.88,
      "collected_at": "2026-12-27T14:51:58+00:00",
      "currency": "USD",
      "license": "US-Public-Domain",
      "period_end": "2026-12-31",
      "period_start": "2025-10-01",
      "platform": "gov_contracts",
      "rank": 1,
      "recipient_code": "785030714",
      "recipient_id": "41694631-0b0f-72ed-221b-29193c88f0d2-C",
      "recipient_name": "OPTUM PUBLIC SECTOR SOLUTIONS, INC.",
      "recipient_uei": "XMUZGJN98231",
      "source": "usaspending",
      "url": "https://www.usaspending.gov/recipient/41694631-0b0f-72ed-221b-29193c88f0d2-C/latest"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of contractor records returned in the current response page. |
| `next_page_token` | Token required to retrieve the subsequent batch of rankings. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of results exist. |
| `results[].rank` | Numerical position of the recipient ordered by total awarded value. |
| `results[].recipient_name` | Legal name of the entity receiving federal awards. |
| `results[].recipient_uei` | Twelve-character Unique Entity Identifier assigned to the organization. |
| `results[].award_amount` | Total dollar amount awarded to the recipient during the aggregated period. |
| `results[].period_start` | Beginning date for the aggregated funding period in YYYY-MM-DD format. |
| `results[].period_end` | Concluding date for the aggregated funding period in YYYY-MM-DD format. |
| `results[].url` | Direct web link to the recipient profile page on USAspending.gov. |

### Notes

- Date filters use YYYY-MM-DD format and cannot be earlier than 2007-10-01.
- Each page yields 20 results; pass next_page_token into page_token with identical search parameters to fetch the next set.
- Valid award_category options are contracts, idvs, grants, loans, and other.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-top-recipients.json`](../../../catalog/models/gov-contracts/us-top-recipients.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-top-recipients
