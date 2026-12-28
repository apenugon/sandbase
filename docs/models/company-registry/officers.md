# Company Registry Directors and Officers API: pricing, parameters and code examples

`company-registry/officers` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fofficers#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

List registered directors, secretaries, and corporate officers for UK and French entities using an official company identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fofficers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fofficers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/officers", "company_id": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/officers', {'company_id': '00445790'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/officers", {
  "company_id": "00445790"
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
	result, err := c.Run(ctx, "company-registry/officers", sandbase.Params{
		"company_id": "00445790",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/officers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `status` | string |  | Status filter: all, active or inactive in search (with registry “gleif” or “fr”) and companies_by_country (which defaults to active); all, active or closed in france_search; all, active or resigned in officers, UK…  |
| `registry` | string |  | Which official register to use: gleif (worldwide, companies with an LEI), uk (Companies House), fr (France), cz (Czechia, detail only), tw (Taiwan, approved companies only), sg (Singapore), pl or pl_associations…  |
| `company_id` | string | yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

Retrieve official records of directors, secretaries, and appointed officers for registered UK and French companies. The query requires a company identification number and optionally accepts registry selection, pagination tokens, and appointment status filters. Each record details officer names, roles, entity types, appointment dates, and source registers.

### Use cases

- Verify active corporate directors during business onboarding and compliance checks.
- Track historical leadership changes and resignations across UK corporate filings.
- Identify whether corporate board members are individual persons or corporate entities.
- Cross-reference company executive rosters against official government filings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/officers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | Yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified number for tw, a UEN such as 197201770G for sg, or a KRS number of up to 10 digits for pl and pl_associations. The register's own page link works too. charges and filings take a UK number; commercial_register and trade_licenses take a Czech one. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |
| `registry` | string | No | Which official register to use: gleif (worldwide, companies with an LEI), uk (Companies House), fr (France), cz (Czechia, detail only), tw (Taiwan, approved companies only), sg (Singapore), pl or pl_associations (Poland, companies or associations and foundations, detail only), or a US state in search: us_ny, us_pa, us_tx, us_co, us_or, us_ct. The default is gleif; officers takes uk (the default) or fr. |
| `status` | string | No | Status filter: all, active or inactive in search (with registry “gleif” or “fr”) and companies_by_country (which defaults to active); all, active or closed in france_search; all, active or resigned in officers, UK only. The default elsewhere is all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "officers",
  "count": 35,
  "next_page_token": "pt1.-6WCsBDJ-fQT1R2DLTcwLLqceNddTCnA7mWZADoU1KCIxzWtPUpvGA4RCz99GxrNaV1OCl3Gv76Tj2FXlEVuP4XoNje-eEhS1EfjB0VfPtDZxCnrI7PinlCFjn2mHMDwG0chXL6TCBK1H7ouAmMUUE6po...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "appointed_on": "2025-04-14",
      "collected_at": "2026-12-27T14:48:07+00:00",
      "company_id": "00445790",
      "license": "UK Statutory / OGL v3.0",
      "name": "TAYLOR, Christopher Jon",
      "officer_type": "individual",
      "platform": "company_registry",
      "rank": 1,
      "registry": "uk",
      "role": "Secretary",
      "role_group": "officers",
      "source_registry": "UK Companies House Public Register",
      "status": "active"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total count of officer records returned in the current response page. |
| `next_page_token` | Token passed into page_token to retrieve the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of officer records exist. |
| `results[].name` | Full name of the appointed officer or corporate body as filed with the register. |
| `results[].role` | Official title or position held by the appointee, such as Director or Secretary. |
| `results[].officer_type` | Classification of the appointee as either an individual or a corporate entity. |
| `results[].appointed_on` | Calendar date when the officer appointment started, formatted as YYYY-MM-DD. |
| `results[].status` | Current standing of the appointment, such as active or resigned. |

### Notes

- UK queries return up to 35 records per page using next_page_token, whereas French queries return all appointments in a single call without token pagination.
- The company_id parameter requires a valid official identifier, such as an 8-character UK company number or a 9-digit French SIREN.
- The status parameter can restrict UK results to active or resigned officers, while French results return all appointments.
- Filings reflect official register entries as recorded, excluding home addresses, birth dates, and identity deduplication.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/officers.json`](../../../catalog/models/company-registry/officers.json) · Store page: https://www.sandbase.ai/model/company-registry/officers
