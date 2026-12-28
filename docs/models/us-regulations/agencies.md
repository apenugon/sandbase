# US Regulations Federal Agency Directory API: pricing, parameters and code examples

`us-regulations/agencies` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fagencies#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List and search federal agencies cataloged in the Federal Register by keyword. Results include agency names, abbreviations, descriptions, website links, and unique slugs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fagencies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fagencies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/agencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/agencies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/agencies", {});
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
	result, err := c.Run(ctx, "us-regulations/agencies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/agencies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns directory records for United States federal agencies, including their identifiers and administrative descriptions. Provide an optional search keyword to locate specific agencies, or browse all records through pagination tokens. Each entry contains a slug string that identifies the agency across other regulatory search endpoints.

### Use cases

- Look up an agency slug to filter subsequent regulatory and document searches.
- Search for specific government bureaus or commissions by name or acronym.
- Assemble a master directory of federal departments, sub-agencies, and their parent entities.
- Extract official website links and operational background descriptions for administrative bodies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/agencies" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "agencies",
  "count": 200,
  "next_page_token": "pt1.RjpJXnd1AJWiecpGFeKj2LtP2QenbDgQNMKnNL7Lo16nNBjq0eN_0plZXTrqKYCkj-5z_4PT3SdxsEqINk_JfH6CHY264laAl5IqzvDIAJQgjwzBKAjVIRI5nRhDInZvTvDO_OYP3HRVQj_5siwTPnUVX...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "us_regulations",
  "results": [
    {
      "agency_id": "557",
      "attribution": "Data from U.S. Federal Register API (https://www.federalregister.gov). Note: It is not an official legal edition; refer to official GovInfo PDF.",
      "description": "ACTION was established by Reorganization Plan No. 1 of 1971, effective July 1, 1971. ACTION's purpose was to mobilize Americans for voluntary service through...",
      "license": "US-Public-Domain",
      "name": "ACTION",
      "platform": "us_regulations",
      "rank": 1,
      "short_name": "ACTION",
      "slug": "action",
      "source": "federal_register",
      "total_count": 474,
      "url": "https://www.federalregister.gov/agencies/action"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].agency_id` | Unique numerical identifier assigned to the agency. |
| `results[].name` | Full official title of the federal agency. |
| `results[].short_name` | Abbreviated name or acronym for the agency. |
| `results[].slug` | URL-friendly string identifier used to filter other endpoints by agency. |
| `results[].description` | Text summary outlining the agency's history, scope, and statutory authority. |
| `results[].website` | Official website URL of the agency, when available. |
| `next_page_token` | Token to supply as page_token in the next request to fetch the following page. |
| `pagination.has_more` | Boolean indicating whether additional records remain after the current page. |

### Notes

- Leave page_token empty on the initial request, then pass back next_page_token without modifying other parameters to navigate pages.
- The keyword parameter accepts search strings up to 100 characters.
- Each page contains up to 200 agency records, and the final page omits next_page_token.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/agencies.json`](../../../catalog/models/us-regulations/agencies.json) · Store page: https://www.sandbase.ai/model/us-regulations/agencies
