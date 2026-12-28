# Government Contracts Polish Tender Details API: pricing, parameters and code examples

`gov-contracts/pl-tender-detail` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fpl-tender-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up full details for a Polish public procurement notice using its BZP number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fpl-tender-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fpl-tender-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/pl-tender-detail", "notice_number": "2026/BZP 00596842/01"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/pl-tender-detail', {'notice_number': '2026/BZP 00596842/01'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/pl-tender-detail", {
  "notice_number": "2026/BZP 00596842/01"
});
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
	result, err := c.Run(ctx, "gov-contracts/pl-tender-detail", sandbase.Params{
		"notice_number": "2026/BZP 00596842/01",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/pl-tender-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `notice_number` | string | yes | Polish BZP notice number such as 2026/BZP 00596842/01, the notice_number on pl_tenders rows; the final /01 can be left out. A notice that does not exist returns an empty result.  |

## Details

This endpoint returns comprehensive data for a single Polish public procurement notice identified by its official BZP number. It provides contracting entity information, Common Procurement Vocabulary classifications, full notice text, and awarded contractor details for result notices. Requests require a BZP notice number.

### Use cases

- Verify awarded contractor names and tax identification numbers for Polish public tenders.
- Extract the full text description and CPV classification codes of a procurement notice.
- Determine whether a tender falls below European Union value thresholds.
- Inspect buyer organization names, locations, and regional jurisdictions in Poland.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/pl-tender-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"notice_number": "2026/BZP 00596842/01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `notice_number` | string | Yes | Polish BZP notice number such as 2026/BZP 00596842/01, the notice_number on pl_tenders rows; the final /01 can be left out. A notice that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "pl_tender_detail",
  "platform": "gov_contracts",
  "results": {
    "attribution": "Poland Public Procurement Office eZamowienia BZP API (https://ezamowienia.gov.pl).",
    "buyer_city": "Oborniki",
    "buyer_country": "PL",
    "buyer_name": "OŚRODEK POMOCY SPOŁECZNEJ",
    "buyer_region": "wielkopolskie",
    "collected_at": "2026-12-27T14:52:22+00:00",
    "contract_natures": [
      "services"
    ],
    "contractors": [
      {
        "company_number": "7870023856",
        "country": "PL",
        "name": "Przedsiębiorstwo Wodociągów i Kanalizacji w Obornikach sp. z o. o.",
        "region": "wielkopolskie"
      }
    ],
    "cpv_codes": [
      "55321000"
    ],
    "description": "Ogłoszenie nr 2026/BZP 00596842 z dnia 2026-12-15 Ogłoszenie o wyniku postępowania Usługi Usługi cateringowe w zakresie przygotowania i dostarczania gotowych...",
    "is_below_eu_threshold": true,
    "license": "PL-Open-Government-API",
    "lot_results": [
      "contract_signed"
    ],
    "notice_number": "2026/BZP 00596842/01",
    "notice_type": "tender_result_notice",
    "ocid": "ocds-148610-e448179d-3fc0-4c96-917a-d58c5f569b0c",
    "platform": "gov_contracts",
    "published_at": "2026-12-15T02:40:05+00:00",
    "source": "pl_ezamowienia",
    "title": "Usługi cateringowe w zakresie przygotowania i dostarczania gotowych posiłków dla uczestników Klubu „Miły dzień” w Obornikach oraz Dziennego Domu Senior+ \"Jag...",
    "url": "https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08df5a54-ba51-a195-2a2b-3b00011e9e9d"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.notice_number` | The official BZP identifier assigned to the procurement notice. |
| `results.buyer_name` | The registered name of the contracting public authority. |
| `results.contractors[].name` | The trade or legal entity name of an awarded contractor. |
| `results.contractors[].company_number` | The national company identification or tax number of the awarded contractor. |
| `results.cpv_codes[]` | Common Procurement Vocabulary codes categorizing the procured goods or services. |
| `results.description` | The complete textual content and specifications of the notice. |
| `results.is_below_eu_threshold` | A boolean indicating if the tender value is below European Union procurement limits. |
| `results.published_at` | The ISO 8601 timestamp indicating when the notice became public. |

### Notes

- The notice number input accepts formats with or without the trailing version segment, such as /01.
- A notice number that does not exist in the registry returns an empty result.
- Contractor lists are only populated on result notices and contract award notices.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/pl-tender-detail.json`](../../../catalog/models/gov-contracts/pl-tender-detail.json) · Store page: https://www.sandbase.ai/model/gov-contracts/pl-tender-detail
