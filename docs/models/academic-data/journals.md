# Academic Data Journal Directory API: pricing, parameters and code examples

`academic-data/journals` · data API · Academic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/academic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=academic-data%2Fjournals#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Search academic journals by title keywords to retrieve ISSN numbers, issuing organizations, and DOI counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fjournals#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fjournals#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "academic-data/journals", "keyword": "nature"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('academic-data/journals', {'keyword': 'nature'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("academic-data/journals", {
  "keyword": "nature"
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
	result, err := c.Run(ctx, "academic-data/journals", sandbase.Params{
		"keyword": "nature",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/academic-data/journals` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words from the journal title, such as Nature.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint searches a directory of academic journals matching title keywords. It returns up to 20 journal records per page, including journal titles, ISSN lists, and registered document counts. Users provide a search keyword and an optional pagination token to advance through results.

### Use cases

- Find standard ISSN codes for an academic journal by searching its title.
- Retrieve journal output volumes and counts of assigned DOIs.
- Look up the organization or imprint associated with a given academic journal.
- Gather ISSN identifiers to feed into downstream paper search endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/academic-data/journals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "nature"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words from the journal title, such as Nature. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "journals",
  "count": 20,
  "next_page_token": "pt1.mZF1eXx1w9aKxaJ2V2m8IhqjBrQHIbxRdTKCvyY7hrGt1nVta14vsF99my9i6OFE2wno3Y9pWt8UGp968NPEQQy_Bbd1cy8iYo_04Xh64N-zOky1vfCRj1DC2TdlgzHaNmZZo2NR8kfqZUfbqAVI7RCTV...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "academic_data",
  "results": [
    {
      "attribution": "Metadata provided by Crossref (https://www.crossref.org); abstracts and full text excluded.",
      "backfile_dois_count": 0,
      "collected_at": "2026-12-27T14:44:34+00:00",
      "current_dois_count": 0,
      "issn_list": [],
      "license": "public_metadata",
      "open_references_ratio": 0,
      "platform": "academic_data",
      "publisher": "Springer Science and Business Media LLC",
      "rank": 1,
      "source": "crossref",
      "subjects": [],
      "title": "NatureJobs",
      "total_count": 291,
      "total_dois_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of journal records returned in the current response. |
| `next_page_token` | Token passed into the next request to fetch the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional result pages are available. |
| `results[].title` | Title of the academic journal. |
| `results[].publisher` | Organization that distributes or issues the journal. |
| `results[].issn_list[]` | International Standard Serial Number assigned to the journal. |
| `results[].total_dois_count` | Total count of Digital Object Identifiers cataloged for this journal. |
| `results[].current_dois_count` | Count of DOIs registered for recently issued content. |
| `results[].open_references_ratio` | Fraction of reference entries in the journal that are open to the public. |

### Notes

- Omit page_token on the initial request, then pass the next_page_token value from the response into page_token to access the following page.
- Each successful request returns up to 20 journals.
- When reaching the final page of results, next_page_token is absent and pagination.has_more is false.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/academic-data/journals.json`](../../../catalog/models/academic-data/journals.json) · Store page: https://www.sandbase.ai/model/academic-data/journals
