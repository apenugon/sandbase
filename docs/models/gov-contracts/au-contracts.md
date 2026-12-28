# Government Contracts Australian Federal Awards API: pricing, parameters and code examples

`gov-contracts/au-contracts` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fau-contracts#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List recently released Australian federal government contracts within a chosen date range of up to 31 days.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fau-contracts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fau-contracts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/au-contracts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/au-contracts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/au-contracts", {});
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
	result, err := c.Run(ctx, "gov-contracts/au-contracts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/au-contracts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `end_date` | string |  | Last publication day, such as 2026-12-10. Sent alone, it covers the 7 days before it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First publication day, such as 2026-12-01, no earlier than 2004-07-01 and at most 31 days before end_date, or before today without it. Without either date you get the last 7 days.  |

## Details

This endpoint returns Australian federal contracts ordered from newest to oldest, including buyer details, contractor names, and values in Australian dollars. It accepts optional start and end dates to query records across an interval of up to 31 days, defaulting to the past seven days if omitted. Responses contain up to 20 contracts per page alongside a token for subsequent pages.

### Use cases

- Track procurement awards issued by federal agencies like the Australian Federal Police.
- Monitor competitor wins and vendor relationships across federal government departments.
- Analyze public sector expenditure trends by evaluating contract values and UNSPSC commodity codes.
- Feed recent Australian federal procurement data into an organizational compliance dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/au-contracts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_date` | string | No | Last publication day, such as 2026-12-10. Sent alone, it covers the 7 days before it. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First publication day, such as 2026-12-01, no earlier than 2004-07-01 and at most 31 days before end_date, or before today without it. Without either date you get the last 7 days. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "au_contracts",
  "count": 20,
  "next_page_token": "pt1._VIBYP3ErmpPFK2F6aYSBkl0EWrKGIfOcvd0QREVAPkmiDAV3vaSj1bkdVypxjKPv1qIcfSbOykP3ak5nW2Efamqcd80JkUQtfyE-ASOAAn6qtc9fg75PtlQS_jKYmc3ypiQXfNdeK5SdaF8byfMllasr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Australian Government AusTender OCDS API (https://api.tenders.gov.au), Department of Finance, licensed under CC BY 3.0 AU. Contact names/emails removed.",
      "award_number": "CN4294137",
      "buyer_id": "41036606436",
      "buyer_name": "Office of the Director of Public Prosecutions",
      "collected_at": "2026-12-27T14:52:15+00:00",
      "contractors": [
        {
          "company_number": "29606001763",
          "country": "AUSTRALIA",
          "name": "Calleo Resourcing Pty Ltd",
          "region": "ACT"
        }
      ],
      "currency": "AUD",
      "description": "Scribe",
      "end_date": "2026-12-24",
      "license": "CC-BY-3.0-AU",
      "ocid": "prod-81f3d7be7f244b65890157c152247433",
      "platform": "gov_contracts",
      "published_at": "2026-12-24T03:37:05+00:00",
      "rank": 1,
      "source": "au_austender",
      "start_date": "2026-10-15",
      "status": "active",
      "title": "G003443",
      "unspsc_codes": [
        "80111600"
      ],
      "url": "https://www.tenders.gov.au/Cn/Show/CN4294137",
      "value_amount": 12263.76
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].award_number` | Unique contract notice identifier. |
| `results[].buyer_name` | Name of the government entity awarding the contract. |
| `results[].contractors[].name` | Registered legal name of the awarded contractor. |
| `results[].description` | Summary of the procured goods or services. |
| `results[].value_amount` | Total monetary worth of the contract in Australian dollars. |
| `results[].start_date` | Commencement date of the contract. |
| `results[].end_date` | Scheduled completion date of the contract. |
| `next_page_token` | Pagination token to provide in the subsequent request to fetch the next set of results. |

### Notes

- Provide dates in YYYY-MM-DD format, with start_date no earlier than 2004-07-01.
- The window between start_date and end_date cannot exceed 31 days; omitting both dates retrieves the previous seven days.
- To fetch subsequent pages, pass next_page_token into page_token while keeping other parameters identical.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/au-contracts.json`](../../../catalog/models/gov-contracts/au-contracts.json) · Store page: https://www.sandbase.ai/model/gov-contracts/au-contracts
