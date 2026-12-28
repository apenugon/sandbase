# Government Contracts Polish Tender Search API: pricing, parameters and code examples

`gov-contracts/pl-tenders` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fpl-tenders#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

Search public procurement notices from the Polish BZP bulletin by keyword, CPV code, buyer name, or publication date range.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fpl-tenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fpl-tenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/pl-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/pl-tenders', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/pl-tenders", {});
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
	result, err := c.Run(ctx, "gov-contracts/pl-tenders", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/pl-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `buyer` | string |  | Words from the buyer's name, such as szpital or gmina, up to 200 characters. Optional.  |
| `keyword` | string |  | Words in Polish to find in the notice title, such as tomograf or remont drogi, up to 100 characters. Optional.  |
| `cpv_code` | string |  | CPV code of what is bought: all 8 digits, such as 72212000 for application software programming, or the first 2 to 7, such as 7221. Finer codes below it are included. Take codes from cpv_codes on any row.  |
| `end_date` | string |  | Last publication day, such as 2026-12-15. Sent alone, it covers the 31 days up to it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | First publication day, such as 2026-12-01, no earlier than 2021-01-01 and at most 30 days before end_date, or before today without it. Without either date you get the last 7 days.  |
| `notice_type` | string |  | Kind of notice: contract_notice for tenders (the default), tender_result_notice for results, agreement change notice for contract changes, notice change notice for corrections, agreement_intention_notice for planned…  |

## Details

This endpoint returns public procurement notices from Poland's BZP bulletin starting from 2021. You can filter tenders by Polish title keywords, CPV classification codes, buyer organization names, notice categories, and publication dates up to a 31-day window. Results return 20 entries per page sorted by publication date.

### Use cases

- Track new public procurement tenders matching specific CPV codes across Polish municipalities.
- Monitor contract awards and results announced by specific Polish public authorities.
- Alert sales teams to government procurement requests for proposals containing targeted Polish keywords.
- Collect historical procurement records within specific 31-day timeframes for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/pl-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `buyer` | string | No | Words from the buyer's name, such as szpital or gmina, up to 200 characters. Optional. |
| `cpv_code` | string | No | CPV code of what is bought: all 8 digits, such as 72212000 for application software programming, or the first 2 to 7, such as 7221. Finer codes below it are included. Take codes from cpv_codes on any row. |
| `end_date` | string | No | Last publication day, such as 2026-12-15. Sent alone, it covers the 31 days up to it. |
| `keyword` | string | No | Words in Polish to find in the notice title, such as tomograf or remont drogi, up to 100 characters. Optional. |
| `notice_type` | string | No | Kind of notice: contract_notice for tenders (the default), tender_result_notice for results, agreement change notice for contract changes, notice change notice for corrections, agreement_intention_notice for planned contracts, contract_performing_notice for completed contracts, small_contract_notice for small contracts, competition_notice and competition_result_notice for design contests, concession_notice, concession_intention_agreement_notice and concession_agreement_notice for concessions, or circumstances_fulfillment_notice for conditions met. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | First publication day, such as 2026-12-01, no earlier than 2021-01-01 and at most 30 days before end_date, or before today without it. Without either date you get the last 7 days. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "pl_tenders",
  "count": 20,
  "next_page_token": "pt1.xHqJJYablAY2UEV2PNwKcq89IFUW_wKZP2EgnTAphIxxfS2IeQOp2Kz1gesC6YDspxy6GtA-M-MxhwrDLDy054xVZz_u3wxGo5k1uINopFD53t0RuYoAVqmUxR5TVWBwG4VcaUdIgXq--UtrrsMyt5TRH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Poland Public Procurement Office eZamowienia BZP API (https://ezamowienia.gov.pl).",
      "buyer_city": "Świecie",
      "buyer_country": "PL",
      "buyer_name": "Vistula-Park Świecie Sp. z o.o.",
      "buyer_region": "kujawsko-pomorskie",
      "collected_at": "2026-12-27T14:52:22+00:00",
      "contract_natures": [
        "services"
      ],
      "cpv_codes": [
        "90910000"
      ],
      "deadline_at": "2026-12-29T08:00:00+00:00",
      "is_below_eu_threshold": true,
      "license": "PL-Open-Government-API",
      "notice_number": "2026/BZP 00608393/01",
      "notice_type": "contract_notice",
      "ocid": "ocds-148610-26457ddb-3bb1-4ada-a5a0-9270693c92d4",
      "platform": "gov_contracts",
      "published_at": "2026-12-21T05:44:19+00:00",
      "rank": 1,
      "source": "pl_ezamowienia",
      "title": "Kompleksowe utrzymanie czystości wewnątrz Hali Widowiskowo-Sportowej, Parku Wodnego w Świeciu",
      "total_count": 956,
      "url": "https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df5f25-750f-f1ae-2a2b-3b0001daa5ce"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of procurement notices returned in the current page. |
| `next_page_token` | The token to supply in the subsequent request to retrieve the next page of results. |
| `results[].notice_number` | The official BZP bulletin identifier for the procurement notice. |
| `results[].title` | The title of the procurement contract in Polish. |
| `results[].buyer_name` | The name of the purchasing organization or authority. |
| `results[].cpv_codes[]` | Common Procurement Vocabulary codes classifying the goods or services. |
| `results[].deadline_at` | The deadline timestamp for submitting bids or requests to participate. |
| `results[].published_at` | The timestamp when the notice appeared in the BZP bulletin. |
| `results[].url` | The direct web link to view the complete notice on the official e-Zamówienia portal. |

### Notes

- Date ranges cannot exceed 31 days per query; if omitted, results default to the last 7 days.
- The start_date cannot be earlier than 2021-01-01.
- Paginate through results by passing next_page_token as page_token in the subsequent query with identical filters.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/pl-tenders.json`](../../../catalog/models/gov-contracts/pl-tenders.json) · Store page: https://www.sandbase.ai/model/gov-contracts/pl-tenders
