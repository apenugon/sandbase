# US Regulations Public Inspection List API: pricing, parameters and code examples

`us-regulations/public-inspection` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fpublic-inspection#inspect)

**Price:** $0.033584 per run in this example (actual price may vary) · **Modes:** sync

List documents filed for public inspection ahead of printing in the Federal Register, with optional filters for agency, document type, and keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.033584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.033584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fpublic-inspection#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fpublic-inspection#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/public-inspection"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/public-inspection', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/public-inspection", {});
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
	result, err := c.Run(ctx, "us-regulations/public-inspection", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/public-inspection` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `agency` | string |  | An agency slug such as food-and-drug-administration, the slug on agencies rows. An unknown slug is rejected before any charge.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `doc_type` | string |  | Document type: rule for final rules, proposed_rule, notice or presidential_document. Every type when left out. public_inspection takes the first three.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns preview regulatory documents available for public inspection before their formal appearance in the Federal Register. Requests accept optional filters for agency slugs, document classifications, search terms, and pagination tokens. Responses supply up to 20 records per page with planned appearance dates and links to inspection PDFs.

### Use cases

- Track upcoming Federal Aviation Administration directives before they appear in the printed register.
- Monitor proposed rules and notices from specific bodies such as the Food and Drug Administration.
- Search pending regulatory filings for specific terms such as tariffs or cosmetic labeling.
- Retrieve direct links to inspection PDFs for early regulatory review workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/public-inspection" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `agency` | string | No | An agency slug such as food-and-drug-administration, the slug on agencies rows. An unknown slug is rejected before any charge. |
| `doc_type` | string | No | Document type: rule for final rules, proposed_rule, notice or presidential_document. Every type when left out. public_inspection takes the first three. |
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "public_inspection",
  "count": 20,
  "next_page_token": "pt1.v8MZdclU-rNBTXcC0WvLSHn2eWROM75wd0p40jTxhw99nmlNOw-8T9Pef1pjN5uNOhtarS2c7Ap3k3dy_GKufcN_KkwKEqZMUvn7eJBc9tBocwRgNpY4SqtWY1esvn4qiH1APSpIiLkdzGMMlg_eLVGVr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "us_regulations",
  "results": [
    {
      "agencies": [
        "Federal Aviation Administration"
      ],
      "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
      "doc_type": "Rule",
      "document_number": "2026-26198",
      "filed_at": "2026-12-22T11:15:00-05:00",
      "filing_type": "special",
      "is_official_legal_edition": false,
      "license": "US-Public-Domain",
      "page_count": 12,
      "pdf_url": "https://public-inspection.federalregister.gov/2026-26198.pdf",
      "platform": "us_regulations",
      "publication_date": "2026-12-28",
      "rank": 1,
      "regular_filings_updated_at": "2026-12-23T08:45:00-05:00",
      "source": "federal_register",
      "special_filings_updated_at": "2026-12-23T11:15:00-05:00",
      "title": "Airworthiness Directives: Airbus Helicopters",
      "total_count": 138,
      "url": "https://www.federalregister.gov/public-inspection/2026-26198/airworthiness-directives-airbus-helicopters"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].document_number` | The unique identification number assigned to the filing. |
| `results[].title` | The official title of the document filed for inspection. |
| `results[].doc_type` | The category of the document, such as Rule or Notice. |
| `results[].agencies[]` | The government agencies responsible for the filing. |
| `results[].filed_at` | The timestamp indicating when the document was posted for public inspection. |
| `results[].publication_date` | The scheduled calendar date for the document to appear in the Federal Register. |
| `results[].pdf_url` | The direct web address of the public inspection PDF file. |
| `next_page_token` | The pagination string to supply as page_token in the subsequent request. |
| `pagination.has_more` | A true or false indicator showing whether additional records remain. |

### Notes

- The doc_type parameter accepts rule, proposed_rule, or notice.
- Pass next_page_token into page_token with all other parameters unchanged to retrieve the next 20 results.
- Supplying an invalid agency slug results in request rejection.
- Search keywords must not exceed 100 characters.

### Pricing

$0.033584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/public-inspection.json`](../../../catalog/models/us-regulations/public-inspection.json) · Store page: https://www.sandbase.ai/model/us-regulations/public-inspection
