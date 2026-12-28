# US Regulations Presidential Documents API: pricing, parameters and code examples

`us-regulations/presidential-documents` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fpresidential-documents#inspect)

**Price:** $0.033584 per run in this example (actual price may vary) · **Modes:** sync

List presidential executive orders, proclamations, determinations, and memoranda with optional filters for president, date range, subtype, and keywords.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.033584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.033584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fpresidential-documents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fpresidential-documents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/presidential-documents"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/presidential-documents', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/presidential-documents", {});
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
	result, err := c.Run(ctx, "us-regulations/presidential-documents", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/presidential-documents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `since` | string |  | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on.  |
| `until` | string |  | Only up to this date, YYYY-MM-DD.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `subtype` | string |  | Kind of presidential document: all (the default), executive_order, proclamation, determination or memorandum.  |
| `president` | string |  | Only documents signed by one president: donald-trump, joe-biden, barack-obama, george-w-bush or william-j-clinton.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns US presidential documents ordered from newest to oldest, returning 20 items per page. Queries can be filtered by specific president, document subtype, keyword, or date bounds. Results include metadata such as titles, document numbers, associated agencies, and links to official GovInfo PDFs.

### Use cases

- Track recent executive orders issued by a specific administration.
- Monitor policy announcements regarding trade or national security by keyword.
- Compile historical proclamations and memoranda within a targeted date range.
- Retrieve direct links to official GovInfo PDF files for compliance records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/presidential-documents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `president` | string | No | Only documents signed by one president: donald-trump, joe-biden, barack-obama, george-w-bush or william-j-clinton. |
| `since` | string | No | Only from this date on, YYYY-MM-DD; for cfr_versions, revisions issued from this date on. |
| `subtype` | string | No | Kind of presidential document: all (the default), executive_order, proclamation, determination or memorandum. |
| `until` | string | No | Only up to this date, YYYY-MM-DD. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "presidential_documents",
  "count": 20,
  "next_page_token": "pt1.yShuaAmXQS9mzpVKYRfD5TyY8k7vEb3JXOpaQq6Npj9t9FbVukG66NmK1AZ5Ank7xT42ZnaYJvAJUTjucC1Sk8jjfklapBjLRA0mgqvz5uKzjj8AKFSHtF1dBYN2KYqCivYExVmVst6pS-DSzWA4CQB2-...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "us_regulations",
  "results": [
    {
      "agencies": [
        "Executive Office of the President"
      ],
      "agency_slugs": [
        "executive-office-of-the-president"
      ],
      "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
      "doc_type": "Presidential Document",
      "document_number": "2026-25792",
      "is_official_legal_edition": false,
      "license": "US-Public-Domain",
      "pdf_url": "https://www.govinfo.gov/content/pkg/FR-2026-12-17/pdf/2026-25792.pdf",
      "platform": "us_regulations",
      "published_at": "2026-12-17",
      "rank": 1,
      "source": "federal_register",
      "title": "Providing for the Closing of Executive Departments and Agencies of the Federal Government on December 24, 2026",
      "total_count": 8633,
      "url": "https://www.federalregister.gov/documents/2026/12/17/2026-25792/providing-for-the-closing-of-executive-departments-and-agencies-of-the-federal-government-on"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of records returned in the current page. |
| `next_page_token` | Pagination token required to fetch the next set of results. |
| `pagination.has_more` | Boolean indicating whether further pages exist. |
| `results[].title` | Full title of the presidential document. |
| `results[].document_number` | Unique identifier assigned to the document. |
| `results[].doc_type` | Category of the document, such as Presidential Document. |
| `results[].published_at` | Date the document was officially released, in YYYY-MM-DD format. |
| `results[].pdf_url` | Web address for the official GovInfo PDF version. |
| `results[].agencies[]` | Federal agencies and executive offices connected to the document. |

### Notes

- Filter dates using the YYYY-MM-DD format for the since and until parameters.
- To view subsequent records, supply next_page_token as the page_token parameter without changing other query values.
- The president parameter only accepts donald-trump, joe-biden, barack-obama, george-w-bush, or william-j-clinton.
- Keyword searches accept text strings up to 100 characters.

### Pricing

$0.033584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/presidential-documents.json`](../../../catalog/models/us-regulations/presidential-documents.json) · Store page: https://www.sandbase.ai/model/us-regulations/presidential-documents
