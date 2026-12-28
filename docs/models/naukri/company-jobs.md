# Naukri Company Jobs API: pricing, parameters and code examples

`naukri/company-jobs` · data API · Naukri · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naukri.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naukri%2Fcompany-jobs#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List active job listings from a specific employer profile on Naukri or Naukrigulf using the company URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naukri%2Fcompany-jobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naukri%2Fcompany-jobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naukri/company-jobs", "url": "https://www.naukri.com/cognizant-overview-4156?tab=jobs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naukri/company-jobs', {'url': 'https://www.naukri.com/cognizant-overview-4156?tab=jobs'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naukri/company-jobs", {
  "url": "https://www.naukri.com/cognizant-overview-4156?tab=jobs"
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
	result, err := c.Run(ctx, "naukri/company-jobs", sandbase.Params{
		"url": "https://www.naukri.com/cognizant-overview-4156?tab=jobs",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naukri/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full company page URL on Naukri or Naukrigulf for company_jobs. Automatically appends tab=jobs if no tab query parameter is present while preserving existing tab parameters; provide direct job page links…  |
| `sort` | string |  | Sets job listing sorting in company_jobs to newest or relevance. Standard search actions are restricted to relevance sorting.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `date_range` | string |  | Filters job publishing dates for company_jobs using any_time, last_24_hours, last_7_days, last_30_days, or last_90_days. These filters are not supported on standard search actions.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns job postings listed under an employer's profile on Naukri or Naukrigulf. It requires the company page URL, with optional parameters to filter by posting date, sort by recency or relevance, and adjust page limits. Each response provides job titles, locations, required experience, skill tags, and vacancy figures.

### Use cases

- Track open positions at target enterprises for competitive recruitment intelligence.
- Aggregate technology requirements from job listings to monitor corporate tool adoption.
- Monitor employer vacancy counts to evaluate corporate expansion across regions.
- Collect direct job links and requirements to populate candidate matching pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naukri/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.naukri.com/cognizant-overview-4156?tab=jobs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full company page URL on Naukri or Naukrigulf for company_jobs. Automatically appends tab=jobs if no tab query parameter is present while preserving existing tab parameters; provide direct job page links to avoid landing on non-job sections. |
| `date_range` | string | No | Filters job publishing dates for company_jobs using any_time, last_24_hours, last_7_days, last_30_days, or last_90_days. These filters are not supported on standard search actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sets job listing sorting in company_jobs to newest or relevance. Standard search actions are restricted to relevance sorting. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_jobs",
  "count": 20,
  "next_page_token": "pt1.7pvaTV1qLTp33EAbo0MmcvwOIqRyGzhur3c4rtEzFnsV0vbQPtEzP_eJmSwAk3JmJsKgiUwWT5v0YivmqfELi4qX0hiGtthwOD8NNUZYmlg-8aqgwSs7Ik6ZOpqUX2M-BRwadlhdUW5HZICt-yqlZpQk8...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "naukri",
  "results": [
    {
      "apply_count": 13,
      "company_name": "Capgemini",
      "company_url": "https://www.naukri.com/capgemini-overview-1288",
      "currency": "INR",
      "employment_type": "Full Time, Permanent",
      "experience": "10-20 Yrs",
      "functional_area": "Consulting",
      "id": "181126021430",
      "industry": "IT Services & Consulting",
      "job_role": "Functional Consultant",
      "location": "Pune, Bengaluru, Mumbai (All Areas)",
      "platform": "naukri",
      "posted_at": "2026-12-25T22:15:55+00:00",
      "salary": "Not Disclosed",
      "skills": [
        "SAP Customer Service"
      ],
      "text": "4-6 years experience in SAP SD with expertise in SAP CS and integration with MM, FI modules|Configure and support SAP SD and CS modules, handle Order-to-Cash...",
      "title": "Sap Sd Cs Functional Consultant",
      "url": "https://www.naukri.com/job-listings-sap-sd-cs-functional-consultant-capgemini-pune-bengaluru-mumbai-all-areas-10-to-20-years-181126021430",
      "vacancy": 5,
      "view_count": 2576,
      "work_mode": "Hybrid"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Job title for the opening. |
| `results[].company_name` | Name of the hiring organization. |
| `results[].location` | Cities and regions where the position is located. |
| `results[].experience` | Required range of work experience for the role. |
| `results[].skills[]` | Key technical and functional skills tagged for the opening. |
| `results[].posted_at` | Timestamp indicating when the job was posted. |
| `results[].work_mode` | Workplace arrangement type, such as Hybrid or Work from office. |
| `results[].vacancy` | Number of open positions for the specific role. |
| `next_page_token` | Token to supply in subsequent requests to retrieve the next page of results. |

### Notes

- Provide a full Naukri or Naukrigulf company profile URL; tab=jobs is appended automatically if omitted.
- Pagination uses next_page_token supplied via page_token with other parameters held constant, and each token remains valid for 24 hours.
- Optional date filtering accepts any_time, last_24_hours, last_7_days, last_30_days, or last_90_days.
- The limit parameter controls the number of results returned per request, accepting integers from 1 to 100 with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naukri/company-jobs.json`](../../../catalog/models/naukri/company-jobs.json) · Store page: https://www.sandbase.ai/model/naukri/company-jobs
