# Company Registry Legal Form Codes API: pricing, parameters and code examples

`company-registry/legal-forms` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Flegal-forms#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List ISO 20275 entity legal form codes and jurisdictional metadata, or look up a specific four-character form code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Flegal-forms#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Flegal-forms#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/legal-forms"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/legal-forms', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/legal-forms", {});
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
	result, err := c.Run(ctx, "company-registry/legal-forms", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/legal-forms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string |  | One code to look up: a 4-character legal form code such as H1UM in legal_forms, or a register code such as RA000598 in registration_authorities. Left out, the whole list is paged.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint provides access to the ISO 20275 legal form directory, detailing business structures across global jurisdictions. You can query a single four-character legal form code or browse through the complete index 50 records at a time. Supplying no query arguments returns the first page of the global legal forms index.

### Use cases

- Translate entity legal form codes found in GLEIF datasets into localized business structure names.
- Validate legal form designations and abbreviations across multiple sovereign jurisdictions.
- Standardize corporate entity types across internal compliance and onboarding systems against ISO 20275.
- Determine the regional subdivision or state jurisdiction where specific corporate structures apply.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/legal-forms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | No | One code to look up: a 4-character legal form code such as H1UM in legal_forms, or a register code such as RA000598 in registration_authorities. Left out, the whole list is paged. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "legal_forms",
  "count": 50,
  "next_page_token": "pt1.W2g3XrUbmtKuOfQGmw-EREGNhgIRFZhlFdL-vawpMtl8Q1JZGQ318JSWGZoWcR9fZRzWyT85wMCzSHAmvthwgPJYR9iRtmQMRChcLK2OaybVPacxMOsoptoqTc9xoeTtCqTMH6ib0zhAevIAXDqSVBiYx...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "code": "09K3",
      "collected_at": "2026-12-27T14:48:20+00:00",
      "country": "FO",
      "country_name": "Faroe Islands",
      "created_on": "2026-02-19",
      "license": "CC0 1.0",
      "local_name": "Samstarvsfelag við ábyrgd",
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "GLEIF Global LEI Index",
      "status": "actv",
      "total_count": 3599,
      "transliterated_name": "Samstarvsfelag við ábyrgd",
      "url": "https://api.gleif.org/api/v1/entity-legal-forms/09K3"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination token to provide as page_token on the subsequent call. |
| `pagination.has_more` | A boolean indicating whether additional pages exist in the query. |
| `results[].code` | The four-character ISO 20275 code representing the legal entity form. |
| `results[].country` | The two-letter ISO country code associated with the legal form. |
| `results[].country_name` | The full name of the country where the legal form is established. |
| `results[].jurisdiction` | The state, province, or sub-national territory where the form applies, if restricted. |
| `results[].local_name` | The legal structure name in its local language. |
| `results[].transliterated_name` | The legal structure name transcribed into Latin characters. |
| `results[].status` | The lifecycle status of the legal form code, such as active. |
| `results[].source_registry` | The authority that recorded the legal entity form specification. |

### Notes

- Provide a single 4-character code in the code parameter to retrieve that specific definition without paging.
- Paginate list responses by supplying next_page_token as the page_token parameter for subsequent requests.
- Each page contains up to 50 entries, and the final page omits next_page_token.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/legal-forms.json`](../../../catalog/models/company-registry/legal-forms.json) · Store page: https://www.sandbase.ai/model/company-registry/legal-forms
