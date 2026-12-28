# ATS Job Boards Company Career Sites Jobs API: pricing, parameters and code examples

`ats-jobs/company-jobs` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompany-jobs#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

List open job postings from an employer's career site using their company name or board URL. Returns job listings with titles, locations, application links, and overall counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompany-jobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompany-jobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/company-jobs", "company": "stripe"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/company-jobs', {'company': 'stripe'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/company-jobs", {
  "company": "stripe"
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
	result, err := c.Run(ctx, "ats-jobs/company-jobs", sandbase.Params{
		"company": "stripe",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ats` | string |  | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse;…  |
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |
| `keyword` | string |  | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name.  |
| `location` | string |  | Words of the location as the employer writes it, such as London or San Francisco.  |
| `department` | string |  | Words of the department, such as Engineering; part of the name works. Greenhouse lists carry no department, so it works only for Ashby, Lever and Workable boards.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `workplace_type` | string |  | Way of working: remote, hybrid or onsite. Leave it out for all. Greenhouse and Workable jobs can only be told apart as remote. onsite also returns jobs that do not state one.  |
| `employment_type` | string |  | Employment type as the employer writes it, such as FullTime on Ashby, Full-time on Lever and Workable, or Intern. Not available for Greenhouse boards.  |

## Details

This endpoint returns current job listings from public career boards hosted on Greenhouse, Lever, Ashby, or Workable. It requires an employer name, an ATS identifier, or a direct career page link. Optional filters allow scoping results by department, location, workplace arrangement, and keywords.

### Use cases

- Track open job positions at target competitor organizations.
- Aggregate live hiring postings for specific technology companies into job search platforms.
- Monitor employer expansion by checking newly listed roles in specific geographic locations.
- Filter an employer's open roles for remote-friendly job opportunities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "stripe"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |
| `ats` | string | No | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse; compensation does not take workable either. |
| `department` | string | No | Words of the department, such as Engineering; part of the name works. Greenhouse lists carry no department, so it works only for Ashby, Lever and Workable boards. |
| `employment_type` | string | No | Employment type as the employer writes it, such as FullTime on Ashby, Full-time on Lever and Workable, or Intern. Not available for Greenhouse boards. |
| `keyword` | string | No | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name. |
| `location` | string | No | Words of the location as the employer writes it, such as London or San Francisco. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `workplace_type` | string | No | Way of working: remote, hybrid or onsite. Leave it out for all. Greenhouse and Workable jobs can only be told apart as remote. onsite also returns jobs that do not state one. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_jobs",
  "count": 20,
  "next_page_token": "pt1.ITKxa936YBfkar3J5GcYX4VXa8r4QirnnzbHZFxE6CVJuT03GJLPNdBh3ajq1YZrJ2dYBL7d7WFIPXbRnhkMs1gqGBimZ37R-cj7BzvfRNh6gWskhvYHGA_PCNxDWtZmWZ8mJVKvK5VClfCODnfCN1Tjt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ats_jobs",
  "results": [
    {
      "apply_url": "https://stripe.com/jobs/search?gh_jid=8138044",
      "ats": "greenhouse",
      "collected_at": "2026-12-27T18:12:26+00:00",
      "company": "stripe",
      "company_name": "Stripe",
      "is_remote": false,
      "job_id": "8138044",
      "location": "San Francisco, CA",
      "platform": "ats_jobs",
      "published_at": "2026-09-18T13:27:51-04:00",
      "rank": 1,
      "title": "Account Executive, AI Sales",
      "total_count": 722,
      "updated_at": "2026-12-15T17:31:45-05:00",
      "url": "https://stripe.com/jobs/search?gh_jid=8138044"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of job records returned in the current page. |
| `next_page_token` | The token string passed to retrieve the subsequent page of listings. |
| `pagination.has_more` | Indicates whether additional pages of jobs are available. |
| `results[].apply_url` | The web address where candidates submit an application for the job. |
| `results[].ats` | The applicant tracking system hosting the career listing. |
| `results[].company_name` | The display name of the employer. |
| `results[].is_remote` | Flag indicating if the posting is tagged as a remote position. |
| `results[].location` | The geographic location or office specified for the role. |
| `results[].title` | The job title of the open position. |
| `results[].total_count` | The total count of job openings matching the search on the employer's board. |

### Notes

- Pass next_page_token into page_token while keeping other parameters identical to step through subsequent pages of 20 results.
- Text filters match substrings literally, meaning queries like 'intern' will also match terms like 'International'.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/company-jobs.json`](../../../catalog/models/ats-jobs/company-jobs.json) · Store page: https://www.sandbase.ai/model/ats-jobs/company-jobs
