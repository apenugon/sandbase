# Government Contracts UK Tender Search API: pricing, parameters and code examples

`gov-contracts/uk-tenders` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fuk-tenders#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

Search UK public procurement notices from Contracts Finder by keyword, date range, or procurement stage.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fuk-tenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fuk-tenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/uk-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/uk-tenders', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/uk-tenders", {});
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
	result, err := c.Run(ctx, "gov-contracts/uk-tenders", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/uk-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `stage` | string |  | Stage of the buy: planning, tender or award, first notices only. Leave it out for all, including later changes.  |
| `keyword` | string |  | Search words such as software or cleaning services; every word must appear. A buyer name or CPV code works too. Up to 100 characters. Optional.  |
| `end_date` | string |  | Last publication day, such as 2026-12-05. Leave it out to reach the newest notices.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First publication day, such as 2026-12-01, no earlier than 2021-01-01. Optional.  |

## Details

This endpoint returns UK public sector contract notices and awards listed since 2021, ordered from newest to oldest. Users can filter records using search terms, CPV codes, procurement stages, and date windows. Each record includes buyer information, awarded vendors, monetary values, and submission deadlines.

### Use cases

- Track open local council tender opportunities matching specific CPV codes.
- Identify awarded suppliers and contract amounts for national public sector projects.
- Monitor procurement notices issued by specific public buyers such as NHS trusts.
- Export public sector procurement records across custom date windows for market analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/uk-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_date` | string | No | Last publication day, such as 2026-12-05. Leave it out to reach the newest notices. |
| `keyword` | string | No | Search words such as software or cleaning services; every word must appear. A buyer name or CPV code works too. Up to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `stage` | string | No | Stage of the buy: planning, tender or award, first notices only. Leave it out for all, including later changes. |
| `start_date` | string | No | First publication day, such as 2026-12-01, no earlier than 2021-01-01. Optional. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "uk_tenders",
  "count": 20,
  "next_page_token": "pt1.4P1cHKVb-16LKtzQDX47v9qdaoSpCzX8WfP_kGkxw1Z23yVSB4oR5SDkCCjZ7chse79ZCT16LMT8CHqJ03wv1khYZiHs8YI5_DeRVY_5HuzYSpgTyZs1BlNbQKSS_01gX6A74NDqnTullA79nFfMdsjbS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Contains public sector information from UK Contracts Finder licensed under the Open Government Licence v3.0.",
      "buyer_id": "GB-CFS-337928",
      "buyer_name": "Watford Borough Council",
      "collected_at": "2026-12-27T14:52:12+00:00",
      "cpv_codes": [
        "64110000"
      ],
      "currency": "GBP",
      "deadline_at": "2026-08-03T00:00:00+01:00",
      "description": "Provision of HYBRID MAIL OFFSITE SOLUTION",
      "license": "OGL-UK-3.0",
      "ocid": "ocds-b5fd17-b43f4e0f-146c-4202-8627-806c4242c6e3",
      "platform": "gov_contracts",
      "published_at": "2026-12-24T17:50:03+00:00",
      "rank": 1,
      "release_id": "d0be86cf-989d-4af9-8898-2e3c266e9bf5-925585",
      "source": "uk_contracts_finder",
      "status": "complete",
      "suppliers": [
        "CFH Docmail Ltd"
      ],
      "tags": [
        "award"
      ],
      "title": "HYBRID MAIL OFFSITE SOLUTION",
      "url": "https://www.contractsfinder.service.gov.uk/Notice/d0be86cf-989d-4af9-8898-2e3c266e9bf5",
      "value_amount": 362664.48
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Title of the procurement notice or contract opportunity. |
| `results[].buyer_name` | Name of the public organization issuing the tender. |
| `results[].value_amount` | Total financial value of the contract in the stated currency. |
| `results[].currency` | Three-letter currency code for the contract value, typically GBP. |
| `results[].deadline_at` | Submission deadline timestamp for the tender notice. |
| `results[].cpv_codes[]` | Common Procurement Vocabulary classification code for the goods or services. |
| `results[].suppliers[]` | Names of winning vendors awarded the contract. |
| `next_page_token` | Token to pass into the page_token parameter for fetching the next page. |

### Notes

- Results return up to 20 records per call, sorted in descending order by notice date.
- To retrieve subsequent pages, supply next_page_token as page_token while keeping all other query parameters identical.
- The start_date and end_date fields require YYYY-MM-DD format, with start_date accepting values from 2021-01-01 onwards.
- The stage filter accepts planning, tender, or award.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/uk-tenders.json`](../../../catalog/models/gov-contracts/uk-tenders.json) · Store page: https://www.sandbase.ai/model/gov-contracts/uk-tenders
