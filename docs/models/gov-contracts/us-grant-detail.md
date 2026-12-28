# Government Contracts US Grant Details API: pricing, parameters and code examples

`gov-contracts/us-grant-detail` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-grant-detail#inspect)

**Price:** $0.001437 per run in this example (actual price may vary) · **Modes:** sync

Get comprehensive details for a specific United States federal funding opportunity using its opportunity identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001437 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001437)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-grant-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-grant-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-grant-detail", "opportunity_id": "345102"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-grant-detail', {'opportunity_id': '345102'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-grant-detail", {
  "opportunity_id": "345102"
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
	result, err := c.Run(ctx, "gov-contracts/us-grant-detail", sandbase.Params{
		"opportunity_id": "345102",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-grant-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `opportunity_id` | string | yes | Opportunity number such as 345102, the opportunity_id on us_grants rows, or a grants.gov link. An opportunity that does not exist returns an empty result.  |

## Details

This endpoint returns detailed information about a single US federal grant opportunity, including applicant eligibility rules, submission deadlines, full descriptions, and agency information. It requires a grant opportunity identifier or valid reference link. Nonexistent identifiers return an empty result.

### Use cases

- Evaluate institutional eligibility criteria for specific federal funding opportunities.
- Track closing deadlines and key dates to schedule grant application timelines.
- Extract Catalog of Federal Domestic Assistance (CFDA) classifications for compliance review.
- Retrieve agency guidelines links and program overviews for application preparation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-grant-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"opportunity_id": "345102"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `opportunity_id` | string | Yes | Opportunity number such as 345102, the opportunity_id on us_grants rows, or a grants.gov link. An opportunity that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_grant_detail",
  "platform": "gov_contracts",
  "results": {
    "agency_code": "HHS-NIH11",
    "agency_name": "National Institutes of Health",
    "archive_date": "2024-12-18",
    "attribution": "This product uses the Grants.gov API but is not endorsed or certified by the U.S. Department of Health and Human Services.",
    "category": "Discretionary",
    "cfda_programs": [
      {
        "cfda_number": "93.121",
        "program_title": "Oral Diseases and Disorders Research"
      }
    ],
    "close_date": "2024-11-18",
    "description": "The NIH Common Fund has established the Gabriella Miller Kids First Pediatric Research Program (Kids First) to develop a pediatric research data resource pop...",
    "eligible_applicants": [
      "Native American tribal governments (Federally recognized)"
    ],
    "funding_categories": [
      "Education"
    ],
    "funding_instruments": [
      "Grant"
    ],
    "guidelines_url": "http://grants.nih.gov/grants/guide/pa-files/PAR-23-075.html",
    "is_cost_sharing": false,
    "license": "US-Public-Domain",
    "open_date": "2022-12-23",
    "opportunity_id": "345102",
    "opportunity_number": "PAR-23-075",
    "platform": "gov_contracts",
    "source": "grants_gov",
    "title": "Small Research Grants for Analyses of Gabriella Miller Kids First Pediatric Research Data (R03 Clinical Trial Not Allowed)",
    "top_agency_name": "Department of Health and Human Services",
    "url": "https://www.grants.gov/search-results-detail/345102"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.opportunity_id` | The unique identifier for the funding opportunity. |
| `results.title` | The official title of the grant opportunity. |
| `results.agency_name` | The name of the federal agency offering the grant. |
| `results.close_date` | The final submission deadline for applications. |
| `results.description` | The full summary detailing the scope and requirements of the funding announcement. |
| `results.eligible_applicants[]` | Specific entity types and organizations qualified to apply. |
| `results.cfda_programs[].cfda_number` | The federal Assistance Listings or CFDA identification number. |
| `results.cfda_programs[].program_title` | The title of the CFDA program linked to the opportunity. |
| `results.guidelines_url` | The web address linking to external application guidelines and instructions. |

### Notes

- The opportunity_id parameter accepts numeric IDs, opportunity numbers, or full Grants.gov URLs.
- Requests for nonexistent opportunities return an empty result object.
- Dates are formatted as YYYY-MM-DD strings.

### Pricing

$0.001437 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-grant-detail.json`](../../../catalog/models/gov-contracts/us-grant-detail.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-grant-detail
