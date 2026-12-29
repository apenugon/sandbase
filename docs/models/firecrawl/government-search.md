# Firecrawl Government Search API: pricing, parameters and code examples

`firecrawl/government-search` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Fgovernment-search#inspect)

**Price:** variable (reference: $0.001) · **Modes:** sync

Use first for any US government, legal, tax, court, permit, statute, regulation, grant or procurement question, before web search: what a city's zoning or planning code allows at an address, which business licence,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fgovernment-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fgovernment-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/government-search", "query": "form 1040 instructions 2025"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/government-search', {'query': 'form 1040 instructions 2025'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/government-search", {
  "query": "form 1040 instructions 2025"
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
	result, err := c.Run(ctx, "firecrawl/government-search", sandbase.Params{
		"query": "form 1040 instructions 2025",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/government-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cites` | string |  | Keep only pages that cite this law or case. A printed citation such as '42 U.S.C. § 1983', '40 CFR part 60', '88 FR 1234', 'Pub. L. 111-148' or '5 U.S. 137', or an id from a result's cites or cited_as such as…  |
| `court` | string |  | Keep only pages labeled for one court, by CourtListener court id, for example 'scotus', 'ca9' or 'nysd'.  |
| `query` | string | yes | What to find, in plain words or the words a page would use: 'form 1040 instructions 2025', 'Travis County food truck permit'. Name the agency, state or city when the caller does.  |
| `top_k` | number |  | Pages to return, 1 to 10. Default 10.  |
| `domain` | string |  | Restrict results to one site, for example irs.gov or texas.gov.  |
| `court_type` | string |  | Keep only pages from one type of court: federal-supreme, federal-appellate, federal-district, federal-bankruptcy, federal-special, military, state-supreme, state-appellate, state-trial, state-special,…  |
| `full_content` | boolean |  | Also return each page's main text as content. Default false. Tens of kilobytes per page; enable only when the pages will be read rather than cited.  |
| `jurisdiction` | string |  | Keep only pages of one jurisdiction: 'us' for federal, 'us-' plus a state's or territory's two-letter code, for example 'us-ca' or 'us-dc'.  |

## Details

The Firecrawl Government Search API searches an index of over 30 million US federal, state, and local government web pages. It requires a text search query and accepts optional filters for specific jurisdictions, domains, courts, and legal citations. Results include page titles, canonical URLs, text snippets, crawl timestamps, and legal references.

### Use cases

- Find municipal zoning requirements, permit steps, and fee schedules for opening a business at a local address.
- Retrieve official IRS tax forms, instructions, and regulatory notices for a specific tax year.
- Locate administrative decisions, federal rules, and court opinions that cite a specific statute or regulation.
- Look up official Social Security Administration program policies, life tables, and annual cost-of-living adjustments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/government-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "form 1040 instructions 2025", "top_k": 5}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | What to find, in plain words or the words a page would use: 'form 1040 instructions 2025', 'Travis County food truck permit'. Name the agency, state or city when the caller does. |
| `top_k` | number | No | Pages to return, 1 to 10. Default 10. |
| `domain` | string | No | Restrict results to one site, for example irs.gov or texas.gov. |
| `full_content` | boolean | No | Also return each page's main text as content. Default false. Tens of kilobytes per page; enable only when the pages will be read rather than cited. |
| `cites` | string | No | Keep only pages that cite this law or case. A printed citation such as '42 U.S.C. § 1983', '40 CFR part 60', '88 FR 1234', 'Pub. L. 111-148' or '5 U.S. 137', or an id from a result's cites or cited_as such as 'us:usc:42:1983'. Finds the rules, guidance and decisions that apply or interpret a provision. |
| `jurisdiction` | string | No | Keep only pages of one jurisdiction: 'us' for federal, 'us-' plus a state's or territory's two-letter code, for example 'us-ca' or 'us-dc'. |
| `court` | string | No | Keep only pages labeled for one court, by CourtListener court id, for example 'scotus', 'ca9' or 'nysd'. |
| `court_type` | string | No | Keep only pages from one type of court: federal-supreme, federal-appellate, federal-district, federal-bankruptcy, federal-special, military, state-supreme, state-appellate, state-trial, state-special, state-attorney-general. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "cites": [
        "us:irb:2006-40:596"
      ],
      "jurisdiction": "us",
      "lang": "en",
      "snippet": ": 61,450 | : 61,500 | And your filing status is–: 0 | And your filing status is–: 17 | And your filing status is–: 0 | And your filing status is–: 622 | And ...",
      "source": "index",
      "title": "1040 (2025) | Internal Revenue Service",
      "updated_at": 1797252091000,
      "url": "https://www.irs.gov/instructions/i1040gi"
    }
  ],
  "results": 5
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results` | The count of result items returned in the response. |
| `data[]` | List of matching government web pages, ordered with the best matches first. |
| `data[].title` | The title of the indexed page or document. |
| `data[].url` | The canonical web URL for the government page or document. |
| `data[].snippet` | An excerpt of page text centered around the matched search terms. |
| `data[].jurisdiction` | The jurisdiction tag assigned to the page, such as 'us' for federal or state codes like 'us-ca'. |
| `data[].cites[]` | Identifiers for statutes, regulations, court cases, or administrative notices cited on the page. |
| `data[].updated_at` | The timestamp when the page was last crawled, represented as Unix epoch milliseconds. |
| `data[].lang` | The primary language code of the page content, such as 'en'. |

### Notes

- The `top_k` parameter accepts an integer between 1 and 10 to limit result count (defaults to 10).
- Setting `full_content` to `true` appends the complete extracted page text to each result item, significantly increasing payload size.
- Filtering by `cites`, `jurisdiction`, or `court` only matches pages with matching index metadata; a zero-result response does not guarantee that no relevant documents exist.
- Results represent raw crawled page text rather than structured database records, so check `updated_at` and on-page dates when citing specific figures.
- Data comes from Firecrawl Government and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/government-search.json`](../../../catalog/models/firecrawl/government-search.json) · Store page: https://www.sandbase.ai/model/firecrawl/government-search
