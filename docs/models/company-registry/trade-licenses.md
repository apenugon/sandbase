# Company Registry Czech Trade Licences API: pricing, parameters and code examples

`company-registry/trade-licenses` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Ftrade-licenses#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List active and historical trade licences for a Czech company or sole trader using its official registration number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Ftrade-licenses#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Ftrade-licenses#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/trade-licenses", "company_id": "00177041"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/trade-licenses', {'company_id': '00177041'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/trade-licenses", {
  "company_id": "00177041"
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
	result, err := c.Run(ctx, "company-registry/trade-licenses", sandbase.Params{
		"company_id": "00177041",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/trade-licenses` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_id` | string | yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns current and expired trade licences for Czech commercial entities, detailing licence categories, subject descriptions, approved activity scopes, and validity dates. Calls require an official Czech company identifier (IČO) of up to eight digits or the direct registry URL. Results appear in pages of 20 entries.

### Use cases

- Verify whether a Czech supplier holds active authorizations for freight or machinery manufacturing.
- Inspect the approved activity scopes of a prospective contractor during vendor onboarding.
- Audit regulatory compliance and licensing history for Czech sole traders.
- Review historical trade categories held by Czech corporate partners across their operating history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/trade-licenses" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "00177041"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | Yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified number for tw, a UEN such as 197201770G for sg, or a KRS number of up to 10 digits for pl and pl_associations. The register's own page link works too. charges and filings take a UK number; commercial_register and trade_licenses take a Czech one. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trade_licenses",
  "count": 20,
  "next_page_token": "pt1.mDy8dnlEty38LJpbsecLBBqvst_4QkxVA7uj4R2XqVOexkuuF9cTU5CViQZvdTG05fusSFQoUmdlPj7UM5cKwtY45gLtG-WH-LjWk739_2C-ZHflfJfBQw8oC3zCpauAeLanPrSr5azhT8rWEtrv2eYm8...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "activity_scopes": [
        "Velkoobchod a maloobchod"
      ],
      "collected_at": "2026-12-27T14:48:10+00:00",
      "company_id": "00177041",
      "issued_on": "1992-01-01",
      "license": "CZ Open Data",
      "license_type": "L",
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "Czech Republic ARES (Ministry of Finance)",
      "status": "active",
      "subject": "Výroba, obchod a služby neuvedené v přílohách 1 až 3 živnostenského zákona",
      "total_count": 74,
      "updated_at": "2026-08-19",
      "url": "https://ares.gov.cz/ekonomicke-subjekty/detail/00177041"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].company_id` | The official Czech business identification number (IČO). |
| `results[].subject` | The primary title or description of the authorized trade. |
| `results[].activity_scopes[]` | Specific commercial activities authorized under the trade licence. |
| `results[].license_type` | A single-letter code classifying the statutory category of the trade licence. |
| `results[].status` | The current state of the licence, such as active. |
| `results[].issued_on` | The date when the trade licence became effective. |
| `results[].source_registry` | The public authority maintaining the official registry record. |
| `next_page_token` | A pagination cursor used to retrieve the following set of 20 records. |

### Notes

- The company_id parameter accepts a Czech IČO of up to 8 digits or the direct link from the official register.
- Each call delivers up to 20 trade licences; pass next_page_token back as page_token with identical parameters to view subsequent records.
- When reaching the final page of records, next_page_token is omitted from the response.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/trade-licenses.json`](../../../catalog/models/company-registry/trade-licenses.json) · Store page: https://www.sandbase.ai/model/company-registry/trade-licenses
