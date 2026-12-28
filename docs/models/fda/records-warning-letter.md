# FDA Records Warning Letter API: pricing, parameters and code examples

`fda/records-warning-letter` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fda.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fda%2Frecords-warning-letter#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Read the violations, cited regulations and requested corrective actions in a letter found with warning_letters, or a pasted fda.gov warning letter URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecords-warning-letter#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecords-warning-letter#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-warning-letter", "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-warning-letter', {'url': 'https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fda/records-warning-letter", {
  "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"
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
	result, err := c.Run(ctx, "fda/records-warning-letter", sandbase.Params{
		"url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fda/records-warning-letter` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Letter page URL from warning_letters, e.g. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026. A missing page is not_found.…  |

## Details

The FDA Records Warning Letter API retrieves the structured metadata and complete text of an individual FDA warning letter, close-out letter, or response letter published on fda.gov. It requires the letter's fda.gov page URL and returns fields such as the company name, MARCS-CMS case number, issuing office, recipient headers, and plain-text letter body.

### Use cases

- Extract cited regulatory violations and required remediation actions from a specific warning letter.
- Retrieve recipient names, job titles, and physical addresses involved in an enforcement notice.
- Review the full body text of letters identified during search queries in compliance workflows.
- Verify whether a posted warning letter includes related close-out or response documentation.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-warning-letter" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Letter page URL from warning_letters, e.g. https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026. A missing page is not_found. Pattern: ^https?://(www\.)?fda\.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/[a-z0-9-]+/?([?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "SCA Pharmaceuticals, LLC",
  "content_current_as_of": "2026-10-13",
  "delivery_method": "VIA ELECTRONIC MAIL READ/DELIVERY RECEIPT REQUESTED",
  "issuing_office": "Center for Drug Evaluation and Research (CDER)",
  "letter_date": "2026-09-14",
  "letter_id": "sca-pharmaceuticals-llc-724202-09142026",
  "letter_type": "WARNING LETTER",
  "marcs_cms_number": "724202",
  "observed_at_ms": 1797263111449,
  "parties": [
    {
      "address": "8821 Knoedl Court, Little Rock, AR, 72205-4600, United States",
      "lines": [
        "Kenneth P. Bonnell"
      ],
      "role": "Recipient"
    }
  ],
  "products": [
    "Drugs"
  ],
  "reference_number": null,
  "text": "WARNING LETTER\nWL # 724202\n\nSeptember 14, 2026\n\nDear Mr. Bonnell:\n\nYou registered your facility with the U.S. Food and Drug Administration (FDA) as an outsou...",
  "url": "https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/sca-pharmaceuticals-llc-724202-09142026"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_name` | Name of the company or entity cited in the warning letter. |
| `letter_date` | Date the letter was issued, formatted as YYYY-MM-DD. |
| `letter_type` | Classification of the document, such as "WARNING LETTER". |
| `marcs_cms_number` | Unique FDA MARCS-CMS tracking number for the enforcement case. |
| `issuing_office` | FDA center or branch responsible for issuing the notice. |
| `parties[].role` | Role of the entity in the letter, such as "Recipient" or "Issuing Office". |
| `parties[].lines[]` | Recipient or office header lines containing individual names, job titles, or division names. |
| `products[]` | Regulated product types referenced in the letter, such as "Drugs". |
| `text` | Complete letter body and content preserved as plain paragraphs separated by newlines. |

### Notes

- The url parameter must point to a valid warning letter path under fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/.
- If the provided URL does not resolve to an active letter page, the API returns a not_found error.
- To find letter URLs by company name, issue date, or product type, query [fda/records-warning-letters](/apis/fda/records-warning-letters).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-warning-letter.json`](../../../catalog/models/fda/records-warning-letter.json) · Store page: https://www.sandbase.ai/model/fda/records-warning-letter
