# ATS Job Boards Open Jobs by Keyword API: pricing, parameters and code examples

`ats-jobs/keyword-counts` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fkeyword-counts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Count open job listings across career boards matching specific keywords, sorted by highest frequency. Takes up to 15 keywords and optional company identifiers or industry categories.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fkeyword-counts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fkeyword-counts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/keyword-counts", "keywords": ["rust", "sales"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/keyword-counts', {'keywords': ['rust', 'sales']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/keyword-counts", {
  "keywords": [
    "rust",
    "sales"
  ]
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
	result, err := c.Run(ctx, "ats-jobs/keyword-counts", sandbase.Params{
		"keywords": []any{"rust", "sales"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/keyword-counts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category` | string |  | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech,…  |
| `keywords` | array | yes | Words or phrases to count, 1 to 15, as an array or a comma-separated string such as rust,python,sales manager. Whole words are matched in the job title, department and team, in any letter case, so java does not count…  |
| `companies` | string |  | Employers to read, as an array or a comma-separated string of up to 6, or 8 in compare_companies, such as greenhouse:stripe,ashby:linear; board links work too. A name without a system is read as Greenhouse. Leave out…  |
| `workplace_type` | string |  | Way of working: remote, hybrid or onsite. Leave it out for all. Greenhouse and Workable jobs can only be told apart as remote. onsite also returns jobs that do not state one.  |

## Details

Returns aggregate counts and metrics for open positions matching specified keywords across public Greenhouse, Lever, Ashby, and Workable boards. The endpoint details the number of matching roles, remote counts, top employers, and sample job titles for each term. Users supply one to fifteen keywords and can optionally restrict the search to specific company boards or industry verticals.

### Use cases

- Track employer demand for specific technical skills across target tech companies.
- Benchmark remote hiring distribution for key business functions.
- Identify which employers have the highest hiring volume for specialized job titles.
- Monitor shifts in skill requirements within selected industry categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/keyword-counts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": ["rust", "sales"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keywords` | array<string> | Yes | Words or phrases to count, 1 to 15, as an array or a comma-separated string such as rust,python,sales manager. Whole words are matched in the job title, department and team, in any letter case, so java does not count JavaScript. Greenhouse jobs are matched on the title only. |
| `category` | string | No | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech, saas_dev and biotech_autonomy. |
| `companies` | string | No | Employers to read, as an array or a comma-separated string of up to 6, or 8 in compare_companies, such as greenhouse:stripe,ashby:linear; board links work too. A name without a system is read as Greenhouse. Leave out category when you use it. |
| `workplace_type` | string | No | Way of working: remote, hybrid or onsite. Leave it out for all. Greenhouse and Workable jobs can only be told apart as remote. onsite also returns jobs that do not state one. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "keyword_counts",
  "count": 2,
  "platform": "ats_jobs",
  "results": [
    {
      "analyzed_job_count": 1615,
      "collected_at": "2026-12-27T18:12:32+00:00",
      "companies_hiring_count": 6,
      "failed_boards": [],
      "keyword": "sales",
      "open_job_count": 137,
      "platform": "ats_jobs",
      "rank": 1,
      "remote_job_count": 63,
      "sample_titles": [
        "Cybersecurity Sales Specialist"
      ],
      "scanned_boards": [
        "greenhouse:anthropic"
      ],
      "share_pct": 8.48,
      "top_companies": [
        {
          "company_name": "Cognition AI",
          "job_count": 76
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].keyword` | The search term or phrase evaluated against job titles and departments. |
| `results[].open_job_count` | Total number of active job postings matching the keyword. |
| `results[].share_pct` | Percentage of total analyzed jobs that match the keyword. |
| `results[].remote_job_count` | Number of matching positions designated as remote work. |
| `results[].sample_titles[]` | Examples of active job titles matching the keyword query. |
| `results[].top_companies[].company_name` | Name of an employer listing matching openings. |
| `results[].top_companies[].job_count` | Number of matching openings available at the specific employer. |
| `results[].scanned_boards[]` | List of career board identifiers included in the search. |

### Notes

- Keywords match whole words inside job titles, departments, and teams, except on Greenhouse boards which match titles only.
- Input accepts between 1 and 15 keywords provided as an array or comma-separated string.
- You can specify up to 6 employers formatted as system:company (such as greenhouse:stripe); omitting employers defaults to scanning up to 6 companies in the specified category.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/keyword-counts.json`](../../../catalog/models/ats-jobs/keyword-counts.json) · Store page: https://www.sandbase.ai/model/ats-jobs/keyword-counts
