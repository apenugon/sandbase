# Company Registry UK Filing History API: pricing, parameters and code examples

`company-registry/filings` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Ffilings#inspect)

**Price:** $0.03 per run in this example (actual price may vary) · **Modes:** sync

List historical filings for a United Kingdom company using its official company number. Results include submission dates, form categories, descriptions, and direct links to official document files.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.03 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Ffilings#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Ffilings#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/filings", "company_id": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/filings', {'company_id': '00445790'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/filings", {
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
	result, err := c.Run(ctx, "company-registry/filings", sandbase.Params{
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

Same call via the path form: `POST /v1/api/company-registry/filings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_id` | string | yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns historical corporate filings for a specified UK company, ordered newest first. Requests require an official UK company number such as an eight-digit sequence or Scottish company code. Responses deliver 25 records per page alongside tokens for navigating subsequent pages.

### Use cases

- Track recent share capital changes and corporate restructuring submissions.
- Retrieve direct links to official filing documents for legal and compliance reviews.
- Inspect historical confirmation statements and balance sheets for counterparty due diligence.
- Monitor corporate registry submissions to detect ownership or director transitions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/filings" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "filings",
  "count": 25,
  "next_page_token": "pt1.VKEHJQeaBX4a1VjnImEzk2AcUKB_yC3OxIkYysGSHbbkxTHLZbARes8dnysiX9h_Pd8AGj1nBTvuTxZ5juKe9Il13TFs79oVDBfgVS1KMM2jC5YfdZOBe3yC8IVAeZ5TExUAK9CeQPCtlvgYDFIS2m8u1...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "collected_at": "2026-12-27T14:48:09+00:00",
      "company_id": "00445790",
      "description": "Cancellation of shares. Statement of capital on 8 December 2026 GBP 393,997,300.63",
      "document_url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history/MzU1OTg2Nzk1NGFkaXF6a2N4/document?format=pdf&download=0",
      "filed_on": "2026-12-16",
      "filing_type": "SH06",
      "license": "UK Statutory / OGL v3.0",
      "page_count": 4,
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "UK Companies House Public Register",
      "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/filing-history"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination cursor used to retrieve the next set of records. |
| `results[].company_id` | The official registration number of the company. |
| `results[].filed_on` | The calendar date the document was registered. |
| `results[].filing_type` | The official form code or statutory filing designation. |
| `results[].description` | A summary detailing the subject of the filing. |
| `results[].document_url` | The direct web address to download the official PDF document. |
| `results[].page_count` | The number of pages contained in the filed document. |
| `results[].source_registry` | The official register that maintains the filing record. |

### Notes

- The company_id parameter requires a valid UK company identifier, such as 00445790 or SC001111.
- Results display up to 25 filing entries per page, ordered from newest to oldest.
- To access the next page, pass next_page_token as the page_token parameter while keeping company_id unchanged.
- The next_page_token field is omitted on the final page of records.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/filings.json`](../../../catalog/models/company-registry/filings.json) · Store page: https://www.sandbase.ai/model/company-registry/filings
