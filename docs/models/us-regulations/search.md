# US Regulations Federal Register Search API: pricing, parameters and code examples

`us-regulations/search` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fsearch#inspect)

**Price:** $0.033584 per run in this example (actual price may vary) · **Modes:** sync

Search Federal Register documents across agencies, document categories, CFR titles, keywords, and publication dates. Returns matching entries with document numbers, excerpts, summaries, and official PDF URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.033584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.033584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/search', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/search", {});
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
	result, err := c.Run(ctx, "us-regulations/search", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `since` | string |  | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on.  |
| `until` | string |  | Only up to this date, YYYY-MM-DD.  |
| `agency` | string |  | An agency slug such as food-and-drug-administration, the slug on agencies rows. An unknown slug is rejected before any charge.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `doc_type` | string |  | Document type: rule for final rules, proposed_rule, notice or presidential_document. Every type when left out. public_inspection takes the first three.  |
| `cfr_title` | integer |  | A CFR title number from 1 to 50, such as 21 for food and drugs or 15 for commerce and foreign trade; cfr_titles has every name.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `significant_only` | string |  | Set true for documents marked as significant rules only. Default false.  |

## Details

This endpoint provides access to Federal Register records, returning twenty records per page based on keyword, agency, document type, CFR title, and date filters. Document records include official document identifiers, publication dates, summaries, and links to the official GovInfo PDF versions. Pagination uses tokens returned in each response to step through result sets.

### Use cases

- Track newly proposed rules and notices issued by specific regulatory agencies.
- Monitor policy updates and final rules that affect specific CFR titles.
- Retrieve direct links to official PDF publications for legal compliance archives.
- Analyze historical regulatory notices matching targeted keywords within a defined date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency` | string | No | An agency slug such as food-and-drug-administration, the slug on agencies rows. An unknown slug is rejected before any charge. |
| `cfr_title` | integer | No | A CFR title number from 1 to 50, such as 21 for food and drugs or 15 for commerce and foreign trade; cfr_titles has every name. |
| `doc_type` | string | No | Document type: rule for final rules, proposed_rule, notice or presidential_document. Every type when left out. public_inspection takes the first three. |
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `significant_only` | string | No | Set true for documents marked as significant rules only. Default false. |
| `since` | string | No | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on. |
| `until` | string | No | Only up to this date, YYYY-MM-DD. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.yclYRyv2Q9NZ3m9gFPjFPytQFu_c3iGRilS9rHE9cymSvXHPdBn0WgKwHx3OxgXyIHBd1ZW9Q9jNeAS3LStsjR_wCPREHN_9533j3FG4ZpSIIq5x7XHiaAFOOHulLxiESymmCPU8BkvUs8i2OzHZcbVh3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "us_regulations",
  "results": [
    {
      "agencies": [
        "Federal Communications Commission"
      ],
      "agency_slugs": [
        "federal-communications-commission"
      ],
      "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
      "doc_type": "Proposed Rule",
      "document_number": "2026-26380",
      "excerpt": "In this document, the Federal Communications Commission (FCC or Commission) adopted a Fourth Notice of Proposed Rulemaking that seeks comment on a proposed f...",
      "is_official_legal_edition": false,
      "license": "US-Public-Domain",
      "pdf_url": "https://www.govinfo.gov/content/pkg/FR-2026-12-28/pdf/2026-26380.pdf",
      "platform": "us_regulations",
      "published_at": "2026-12-28",
      "rank": 1,
      "source": "federal_register",
      "summary": "In this document, the Federal Communications Commission (FCC or Commission) adopted a Fourth Notice of Proposed Rulemaking that seeks comment on a proposed f...",
      "title": "Promoting Technological Solutions To Combat Contraband Wireless Device Use in Correctional Facilities",
      "total_count": 10000,
      "url": "https://www.federalregister.gov/documents/2026/12/28/2026-26380/promoting-technological-solutions-to-combat-contraband-wireless-device-use-in-correctional"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of Federal Register documents included in the current response page. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of search results remain available. |
| `results[].document_number` | The unique identifying number assigned to the Federal Register publication. |
| `results[].title` | The title of the Federal Register publication. |
| `results[].doc_type` | The classification of the publication, such as Proposed Rule, Notice, or Rule. |
| `results[].agencies[]` | The name of the federal agency that issued the document. |
| `results[].published_at` | The publication date in YYYY-MM-DD format. |
| `results[].pdf_url` | The URL linking to the official legal edition PDF on GovInfo. |
| `results[].total_count` | The total count of matching records, which caps at 10,000. |

### Notes

- Each page yields up to 20 documents; pass next_page_token back as page_token without modifying other parameters to load subsequent pages.
- The total_count field caps at 10,000; specify narrower since and until date ranges to reach deeper result subsets.
- Dates for since and until must follow the YYYY-MM-DD format.
- Agency identifiers must use the agency slug format, and CFR title numbers accept integers from 1 to 50.

### Pricing

$0.033584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/search.json`](../../../catalog/models/us-regulations/search.json) · Store page: https://www.sandbase.ai/model/us-regulations/search
