# US Regulations CFR Section Text API: pricing, parameters and code examples

`us-regulations/cfr-section` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fcfr-section#inspect)

**Price:** $0.002876 per run in this example (actual price may vary) · **Modes:** sync

Get the text and heading of a specific Code of Federal Regulations section using its title number and section identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002876 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002876)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fcfr-section#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fcfr-section#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/cfr-section", "cfr_title": 21, "section": "701.30"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/cfr-section', {'cfr_title': 21, 'section': '701.30'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/cfr-section", {
  "cfr_title": 21,
  "section": "701.30"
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
	result, err := c.Run(ctx, "us-regulations/cfr-section", sandbase.Params{
		"cfr_title": 21,
		"section": "701.30",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/cfr-section` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `section` | string | yes | A CFR section number such as 701.30, the section on cfr_search rows. An unknown section returns an empty result.  |
| `cfr_title` | integer | yes | A CFR title number from 1 to 50, such as 21 for food and drugs or 15 for commerce and foreign trade; cfr_titles has every name.  |

## Details

This endpoint returns the regulatory text of an individual Code of Federal Regulations section up to 25,000 characters. Requests require a CFR title number between 1 and 50 along with a section identifier string. The output includes the part designation, section heading, content body, and truncation indicator.

### Use cases

- Display current regulatory requirements alongside internal corporate compliance checklists.
- Retrieve specific food and drug labeling rules for automated product review pipelines.
- Verify whether a federal rule section exceeds the 25,000-character text threshold.
- Cross-reference administrative code clauses during legal and regulatory research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/cfr-section" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cfr_title": 21, "section": "701.30"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cfr_title` | integer | Yes | A CFR title number from 1 to 50, such as 21 for food and drugs or 15 for commerce and foreign trade; cfr_titles has every name. |
| `section` | string | Yes | A CFR section number such as 701.30, the section on cfr_search rows. An unknown section returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cfr_section",
  "platform": "us_regulations",
  "results": {
    "attribution": "Full regulatory text parsed from official U.S. Government Publishing Office GovInfo bulk XML (https://www.govinfo.gov/bulkdata/ECFR).",
    "cfr_title": 21,
    "heading": "§ 701.30   Ingredient names established for cosmetic ingredient labeling.",
    "is_truncated": false,
    "license": "US-Public-Domain",
    "part": "701",
    "platform": "us_regulations",
    "section": "701.30",
    "source": "govinfo",
    "text": "The Commissioner establishes the following names for the purpose of cosmetic ingredient labeling pursuant to paragraph (e) of § 701.3:\nChemical name or descr...",
    "updated_at": "2026-12-23",
    "xml_url": "https://www.govinfo.gov/bulkdata/ECFR/title-21/ECFR-title21.xml"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.cfr_title` | Title number of the Code of Federal Regulations from 1 to 50. |
| `results.heading` | Official section identifier and section title heading. |
| `results.part` | CFR part number containing the requested section. |
| `results.section` | CFR section number returned for the query. |
| `results.text` | Full regulatory text content of the section up to 25,000 characters. |
| `results.is_truncated` | Boolean flag indicating whether the text was cut off at the length limit. |
| `results.updated_at` | Date stamp indicating when the source data was last refreshed. |
| `results.xml_url` | Direct URL to the bulk XML file containing the title data. |

### Notes

- Requires a valid CFR title integer between 1 and 50 and a section string such as '701.30'.
- Returned text is limited to 25,000 characters, and is_truncated indicates if the output was cut.
- Supplying an unknown or invalid section identifier returns an empty result object.

### Pricing

$0.002876 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/cfr-section.json`](../../../catalog/models/us-regulations/cfr-section.json) · Store page: https://www.sandbase.ai/model/us-regulations/cfr-section
