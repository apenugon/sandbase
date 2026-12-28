# ATS Job Boards Recently Posted Jobs API: pricing, parameters and code examples

`ats-jobs/recent-jobs` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Frecent-jobs#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

List recently added or modified job listings across public career boards for specified companies or industry categories. Accepts company handles, industry categories, search keywords, and lookback timeframes.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Frecent-jobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Frecent-jobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/recent-jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/recent-jobs', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/recent-jobs", {});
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
	result, err := c.Run(ctx, "ats-jobs/recent-jobs", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/recent-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name.  |
| `category` | string |  | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech,…  |
| `companies` | string |  | Employers to read, as an array or a comma-separated string of up to 6, or 8 in compare_companies, such as greenhouse:stripe,ashby:linear; board links work too. A name without a system is read as Greenhouse. Leave out…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `since_days` | integer |  | How many days back to look, 1 to 90. The default is 14.  |
| `workplace_type` | string |  | Way of working: remote, hybrid or onsite. Leave it out for all. Greenhouse and Workable jobs can only be told apart as remote. onsite also returns jobs that do not state one.  |

## Details

Retrieve job openings posted or refreshed within a selected number of days across multiple ATS platforms like Greenhouse, Lever, Ashby, and Workable. Query listings by passing up to six specific company identifiers or select a pre-indexed industry category. Results are ordered newest first and returned in batches of twenty.

### Use cases

- Track fresh employment opportunities at target technology companies within the last two weeks.
- Monitor competitor hiring activity across specific engineering or legal departments.
- Feed an external job discovery aggregator with recently modified listings across the AI industry.
- Identify newly listed remote positions from selected target employers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/recent-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech, saas_dev and biotech_autonomy. |
| `companies` | string | No | Employers to read, as an array or a comma-separated string of up to 6, or 8 in compare_companies, such as greenhouse:stripe,ashby:linear; board links work too. A name without a system is read as Greenhouse. Leave out category when you use it. |
| `keyword` | string | No | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `since_days` | integer | No | How many days back to look, 1 to 90. The default is 14. |
| `workplace_type` | string | No | Way of working: remote, hybrid or onsite. Leave it out for all. Greenhouse and Workable jobs can only be told apart as remote. onsite also returns jobs that do not state one. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recent_jobs",
  "count": 20,
  "next_page_token": "pt1.YKezZ53FGECQEISoIdikSsL4Flztr9ghZozDwdtUj9p6cHBQ9usOMfq2hZ7cI9xFenn8hZOkj6WKn6TjNGrdUXSR1zDszglPV0oZ-q7NT8VcN7vL0vIa6aTaaVIjA8J2cv9-XRGs4ewBEABiJSIxtaPOm...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ats_jobs",
  "results": [
    {
      "apply_url": "https://jobs.ashbyhq.com/Perplexity/e0a58c4c-aabe-47c5-b5da-d5ce9ee657c2/application",
      "ats": "ashby",
      "collected_at": "2026-12-27T18:12:24+00:00",
      "company": "perplexity",
      "company_name": "Perplexity AI",
      "compensation_summary": "$250K – $350K • Offers Equity",
      "department": "Finance",
      "employment_type": "FullTime",
      "is_remote": true,
      "job_id": "e0a58c4c-aabe-47c5-b5da-d5ce9ee657c2",
      "location": "San Francisco",
      "platform": "ats_jobs",
      "published_at": "2026-12-26T23:09:57.263000+00:00",
      "rank": 1,
      "salary_currency": "USD",
      "salary_max": 350000,
      "salary_min": 250000,
      "team": "Finance",
      "title": "AI Insights Lead",
      "total_count": 411,
      "updated_at": "2026-12-26T23:09:57.263000+00:00",
      "url": "https://jobs.ashbyhq.com/Perplexity/e0a58c4c-aabe-47c5-b5da-d5ce9ee657c2",
      "workplace_type": "hybrid"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of job records returned in the current response page. |
| `next_page_token` | Token to pass into the subsequent request to retrieve the next page of results. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of job listings are available. |
| `results[].ats` | The applicant tracking system hosting the job posting. |
| `results[].company_name` | The display name of the hiring employer. |
| `results[].title` | The title of the open job role. |
| `results[].published_at` | Timestamp indicating when the job was originally posted. |
| `results[].updated_at` | Timestamp indicating when the listing was most recently edited or refreshed. |
| `results[].workplace_type` | The workplace arrangement format, such as hybrid, remote, or onsite. |
| `results[].apply_url` | The direct link to the candidate application page. |

### Notes

- Specify companies using the format ats:name (such as greenhouse:stripe or ashby:linear) up to a maximum of six employers.
- Lookback period ranges from 1 to 90 days via since_days, defaulting to 14 days.
- Pagination advances by passing the next_page_token value into page_token on subsequent calls.
- Greenhouse and Workable entries do not include compensation data and distinguish workplace types only if marked remote.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/recent-jobs.json`](../../../catalog/models/ats-jobs/recent-jobs.json) · Store page: https://www.sandbase.ai/model/ats-jobs/recent-jobs
