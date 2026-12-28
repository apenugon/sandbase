# US Regulations Open Comment Periods API: pricing, parameters and code examples

`us-regulations/open-comments` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fopen-comments#inspect)

**Price:** $0.033584 per run in this example (actual price may vary) · **Modes:** sync

List federal regulatory documents whose public comment periods remain open, with optional filtering by agency slug or search keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.033584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.033584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fopen-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fopen-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/open-comments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/open-comments', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/open-comments", {});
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
	result, err := c.Run(ctx, "us-regulations/open-comments", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/open-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `agency` | string |  | An agency slug such as food-and-drug-administration, the slug on agencies rows. An unknown slug is rejected before any charge.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns Federal Register documents currently open for public feedback, returning 20 records per page. Queries can be filtered by an agency slug or a keyword string up to 100 characters. Each entry contains document classifications, summaries, agency details, and direct links to official PDF files.

### Use cases

- Track active public consultation windows for proposed administrative rules.
- Monitor open feedback opportunities matching specific industry keywords like tariff.
- Feed compliance dashboards that alert legal teams to pending regulatory comment deadlines.
- Retrieve direct links to official GovInfo PDFs for rules currently accepting input.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/open-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency` | string | No | An agency slug such as food-and-drug-administration, the slug on agencies rows. An unknown slug is rejected before any charge. |
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "open_comments",
  "count": 20,
  "next_page_token": "pt1.3RT447lAHGjnpsVWOAgddJIvkH6odaRfGEdDUqpcVwksXBiX_HjOgNXYe61LPa_Ga_dpB-9SY2xNFiraaKL44BNVdhqgQMkxtnA1bVbH6kk8LDRECXthYbPF2EV3T0i9C5sBDaQCfwM2tz7TNa2JnA8V_...",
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
      "total_count": 1065,
      "url": "https://www.federalregister.gov/documents/2026/12/28/2026-26380/promoting-technological-solutions-to-combat-contraband-wireless-device-use-in-correctional"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of document records returned in the current response. |
| `next_page_token` | Token to pass into the page_token parameter for retrieving the next page. |
| `results[].document_number` | Unique identification number assigned to the document. |
| `results[].title` | Headline title of the regulatory document. |
| `results[].doc_type` | Classification of the document, such as Proposed Rule or Notice. |
| `results[].agencies[]` | Names of federal agencies associated with the document. |
| `results[].pdf_url` | Link to the official government PDF edition of the document. |
| `results[].published_at` | Official release date of the document in YYYY-MM-DD format. |
| `results[].total_count` | Total count of matching documents across all pages for the active search. |

### Notes

- Pagination works by passing next_page_token back as the page_token parameter on the next request while keeping other parameters unchanged.
- The keyword parameter accepts English search terms up to 100 characters.
- The agency parameter requires a standard slug format, such as federal-communications-commission.
- Each call returns up to 20 documents, and the last page omits next_page_token.

### Pricing

$0.033584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/open-comments.json`](../../../catalog/models/us-regulations/open-comments.json) · Store page: https://www.sandbase.ai/model/us-regulations/open-comments
