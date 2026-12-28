# Government Contracts US Grant Search API: pricing, parameters and code examples

`gov-contracts/us-grants` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fus-grants#inspect)

**Price:** $0.019188 per run in this example (actual price may vary) · **Modes:** sync

Search federal funding opportunities from Grants.gov using keywords, agency codes, funding categories, and opportunity status filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-grants#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fus-grants#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/us-grants"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/us-grants', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/us-grants", {});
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
	result, err := c.Run(ctx, "gov-contracts/us-grants", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/us-grants` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `status` | string |  | Which opportunities: posted (default), forecasted, closed, archived or posted_or_forecasted.  |
| `keyword` | string |  | Search words such as artificial intelligence or clean energy, up to 100 characters. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `agency_code` | string |  | Grants.gov agency code such as NSF, HHS-NIH11 or DOD-AMRAA, the agency_code on us_grants rows. Only that exact code is matched: a parent code such as DOD leaves out the bodies under it.  |
| `funding_category` | string |  | Funding area code, such as ST science and technology, HL health, ED education, ENV environment or AG agriculture.  |

## Details

This endpoint returns United States federal grant opportunities along with dates, awarding agencies, CFDA numbers, and listing URLs. Callers can filter by agency code, funding category, opportunity status, or keywords. Results return in batches of 20 opportunities per page.

### Use cases

- Find open biomedical and health research funding opportunities from the National Institutes of Health.
- Monitor forecasted grants in science, technology, and environmental categories before applications open.
- Search federal grant announcements matching specific keywords like artificial intelligence or clean energy.
- Extract CFDA assistance numbers and application close dates for active federal solicitations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/us-grants" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency_code` | string | No | Grants.gov agency code such as NSF, HHS-NIH11 or DOD-AMRAA, the agency_code on us_grants rows. Only that exact code is matched: a parent code such as DOD leaves out the bodies under it. |
| `funding_category` | string | No | Funding area code, such as ST science and technology, HL health, ED education, ENV environment or AG agriculture. |
| `keyword` | string | No | Search words such as artificial intelligence or clean energy, up to 100 characters. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `status` | string | No | Which opportunities: posted (default), forecasted, closed, archived or posted_or_forecasted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "us_grants",
  "count": 20,
  "next_page_token": "pt1.9ZkbkpmXVFSYgukkwO3aB4y7RopNpV2Qqo-7drypzAACe0xg6_WjIgYdME0sN-9Ou5G0M_mHqiZ8g7pr4BMzBLuyVGe5-KXivp_9L6qWl5d62RG7XOLmQOnW9qqkdbX33rInvx7LZEVKZ6KbVCD6eI-DC...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "agency_code": "HHS-NIH11",
      "agency_name": "National Institutes of Health",
      "attribution": "This product uses the Grants.gov API but is not endorsed or certified by the U.S. Department of Health and Human Services.",
      "cfda_numbers": [
        "93.279"
      ],
      "close_date": "2028-01-07",
      "collected_at": "2026-12-27T14:52:06+00:00",
      "doc_type": "synopsis",
      "license": "US-Public-Domain",
      "open_date": "2024-10-29",
      "opportunity_id": "356893",
      "opportunity_number": "PAR-25-144",
      "platform": "gov_contracts",
      "rank": 1,
      "source": "grants_gov",
      "status": "posted",
      "title": "Dissemination and Implementation Research in Health (R01 Clinical Trial Optional)",
      "total_count": 803,
      "url": "https://www.grants.gov/search-results-detail/356893"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of grant opportunity records returned in the current response. |
| `next_page_token` | Token to pass as page_token in the next request to fetch the next set of records. |
| `results[].opportunity_id` | Unique numerical identifier assigned to the grant opportunity. |
| `results[].opportunity_number` | Official solicitation or announcement code assigned by the awarding agency. |
| `results[].title` | Full title of the grant opportunity. |
| `results[].agency_code` | Exact Grants.gov code for the funding agency or sub-agency. |
| `results[].agency_name` | Name of the awarding government organization. |
| `results[].cfda_numbers[]` | Catalog of Federal Domestic Assistance program number tied to the funding. |
| `results[].open_date` | Start date when the grant solicitation opened. |
| `results[].close_date` | Deadline date for grant application submissions. |

### Notes

- Each request returns up to 20 items; pass next_page_token as page_token to fetch subsequent pages until next_page_token is null.
- The agency_code parameter requires an exact match such as HHS-NIH11; broader parent codes like DOD do not return opportunities from subordinate divisions.
- The keyword parameter accepts query terms up to 100 characters in length.
- Opportunity status defaults to posted, with options for forecasted, closed, archived, or posted_or_forecasted.

### Pricing

$0.019188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/us-grants.json`](../../../catalog/models/gov-contracts/us-grants.json) · Store page: https://www.sandbase.ai/model/gov-contracts/us-grants
