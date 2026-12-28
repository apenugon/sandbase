# Academic Data Research Trends API: pricing, parameters and code examples

`academic-data/research-trends` · data API · Academic Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/academic-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=academic-data%2Fresearch-trends#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get aggregated research volume counts grouped by year, document type, issuing organization, journal, and funder based on query filters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fresearch-trends#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=academic-data%2Fresearch-trends#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "academic-data/research-trends", "keyword": "graphene"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('academic-data/research-trends', {'keyword': 'graphene'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("academic-data/research-trends", {
  "keyword": "graphene"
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
	result, err := c.Run(ctx, "academic-data/research-trends", sandbase.Params{
		"keyword": "graphene",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/academic-data/research-trends` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Search word, up to 200 characters, matched against title, author, journal and other bibliographic data.  |
| `end_date` | string |  | Last publication day, YYYY-MM-DD, included.  |
| `paper_type` | string |  | Type of work: journal-article, proceedings-article, posted-content for preprints, book, book-chapter, monograph, edited-book, reference-entry, dissertation, report, dataset, peer-review, standard or grant.  |
| `start_date` | string |  | First publication day, YYYY-MM-DD.  |

## Details

This endpoint returns bibliographic metrics broken down by year, work type, journal venue, issuing entity, and funding organization. Requests require at least one filter parameter such as a keyword, document category, or date range. Output lists up to 50 aggregated entries per category without abstracts or full-text content.

### Use cases

- Track annual research output volume for a specific topic or material over time.
- Identify the primary funding agencies supporting work in a given scientific domain.
- Determine the top academic journals covering a target subject area.
- Analyze the distribution of document types released within a specific date interval.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/academic-data/research-trends" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "graphene"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end_date` | string | No | Last publication day, YYYY-MM-DD, included. |
| `keyword` | string | No | Search word, up to 200 characters, matched against title, author, journal and other bibliographic data. |
| `paper_type` | string | No | Type of work: journal-article, proceedings-article, posted-content for preprints, book, book-chapter, monograph, edited-book, reference-entry, dissertation, report, dataset, peer-review, standard or grant. |
| `start_date` | string | No | First publication day, YYYY-MM-DD. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "research_trends",
  "platform": "academic_data",
  "results": {
    "attribution": "Metadata provided by Crossref (https://www.crossref.org); abstracts and full text excluded.",
    "collected_at": "2026-12-27T14:44:29+00:00",
    "funders": [
      {
        "count": 38667,
        "name": "National Natural Science Foundation of China"
      }
    ],
    "journals": [
      {
        "count": 5805,
        "name": "Physical Review B"
      }
    ],
    "keyword": "graphene",
    "license": "public_metadata",
    "platform": "academic_data",
    "published_years": [
      {
        "count": 17919,
        "name": "2025"
      }
    ],
    "publishers": [
      {
        "count": 73455,
        "name": "Elsevier BV"
      }
    ],
    "source": "crossref",
    "total_results": 259588,
    "work_types": [
      {
        "count": 212948,
        "name": "Journal Article"
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.total_results` | Total number of matching records found across all categories. |
| `results.published_years[].name` | Calendar year associated with the records. |
| `results.published_years[].count` | Number of works indexed for the specified year. |
| `results.work_types[].name` | Classification category of the academic work, such as journal article or conference paper. |
| `results.work_types[].count` | Number of matching works under the specified category. |
| `results.publishers[].name` | Name of the issuing organization. |
| `results.publishers[].count` | Number of matching records issued by the organization. |
| `results.journals[].name` | Title of the journal venue. |
| `results.funders[].name` | Name of the funding or grant organization. |

### Notes

- At least one filter parameter (keyword, paper_type, start_date, or end_date) is required.
- Dates must follow the YYYY-MM-DD format.
- Category breakdowns return up to 50 entries each.
- Abstracts and full-text content are excluded from all results.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/academic-data/research-trends.json`](../../../catalog/models/academic-data/research-trends.json) · Store page: https://www.sandbase.ai/model/academic-data/research-trends
