# Company Registry Entities by Country API: pricing, parameters and code examples

`company-registry/companies-by-country` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fcompanies-by-country#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List legal entities, funds, and branches registered with a Legal Entity Identifier in a specified country. Accepts a two-letter country code and optional filters for status, entity type, and registration standing.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcompanies-by-country#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcompanies-by-country#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/companies-by-country", "country": "DE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/companies-by-country', {'country': 'DE'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/companies-by-country", {
  "country": "DE"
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
	result, err := c.Run(ctx, "company-registry/companies-by-country", sandbase.Params{
		"country": "DE",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/companies-by-country` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `status` | string |  | Status filter: all, active or inactive in search (with registry “gleif” or “fr”) and companies_by_country (which defaults to active); all, active or closed in france_search; all, active or resigned in officers, UK…  |
| `country` | string | yes | Two-letter country code such as DE, US or GB. Required in companies_by_country; in search it works only with registry “gleif”.  |
| `lei_status` | string |  | State of the LEI registration: all (the default), issued, lapsed or retired.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `entity_type` | string |  | Kind of entity: all (the default), general, fund, branch or sole_proprietor.  |

## Details

This endpoint returns legal entities with an LEI for a given jurisdiction, delivered in pages of 20 records. It requires a two-letter country code, such as DE or US. Callers can filter records by business status, entity type, or LEI registration state.

### Use cases

- Compile lists of registered funds and corporate branches operating in a specific country.
- Verify corporate addresses and local registration authority identifiers across German businesses.
- Filter entities by active or lapsed Legal Entity Identifier registration states for compliance auditing.
- Enrich internal databases with international legal form codes and LEI records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/companies-by-country" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"country": "DE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | Yes | Two-letter country code such as DE, US or GB. Required in companies_by_country; in search it works only with registry “gleif”. |
| `entity_type` | string | No | Kind of entity: all (the default), general, fund, branch or sole_proprietor. |
| `lei_status` | string | No | State of the LEI registration: all (the default), issued, lapsed or retired. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |
| `status` | string | No | Status filter: all, active or inactive in search (with registry “gleif” or “fr”) and companies_by_country (which defaults to active); all, active or closed in france_search; all, active or resigned in officers, UK only. The default elsewhere is all. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "companies_by_country",
  "count": 20,
  "next_page_token": "pt1.6hY_sQ5xVo2etaS5AXGOhOa74Tt4tSLC_RzZS9PypX1l9lNWvWkJnW2JTSXaCA0lHtSvTRgEEO84QyirgVnmG_rBvxSWh7gJUwSf3tCT34x7e1lNvi2QHq32NEOO9-K-Wjfsh_1s4jdHGzHSUw8NNMusL...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "address": "Eggersdorfer Straße 29, Berlin, DE-BE, 10315, DE",
      "city": "Berlin",
      "collected_at": "2026-12-27T14:48:19+00:00",
      "company_id": "9845007140CA10DFA711",
      "country": "DE",
      "founded_on": "2023-07-14T00:00:00+00:00",
      "jurisdiction": "DE",
      "legal_form": "2HBR",
      "lei": "9845007140CA10DFA711",
      "license": "CC0 1.0",
      "name": "Steph Zebisch VA - Service UG (haftungsbeschränkt)",
      "platform": "company_registry",
      "postal_code": "10315",
      "rank": 1,
      "registration_authority": "RA000217",
      "registration_id": "HRB 254642",
      "registry": "gleif",
      "source_registry": "GLEIF Global LEI Index",
      "status": "active",
      "total_count": 245800,
      "updated_at": "2026-12-26T13:18:31+00:00",
      "url": "https://search.gleif.org/#/record/9845007140CA10DFA711"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of entity records returned in the current response page. |
| `next_page_token` | Token to pass in the subsequent call to fetch the next page of records. |
| `pagination.has_more` | Boolean indicating whether additional pages of results are available. |
| `results[].name` | Registered legal name of the entity. |
| `results[].lei` | 20-character Legal Entity Identifier code assigned to the entity. |
| `results[].registration_id` | Local business register identifier or trade register number. |
| `results[].legal_form` | Code identifying the legal form of the business entity. |
| `results[].address` | Complete registered physical address of the company. |
| `results[].status` | Operational status of the entity, such as active or inactive. |
| `results[].total_count` | Total count of matching entities found across all pages for the query. |

### Notes

- The country parameter requires an ISO two-letter country code such as DE, US, or GB.
- Results return up to 20 records per page.
- To access subsequent pages, supply the next_page_token from the previous response as the page_token parameter with all other parameters unchanged.
- The final page of results contains no next_page_token value.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/companies-by-country.json`](../../../catalog/models/company-registry/companies-by-country.json) · Store page: https://www.sandbase.ai/model/company-registry/companies-by-country
