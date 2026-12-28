# ATS Job Boards Company Jobs With Salary API: pricing, parameters and code examples

`ats-jobs/compensation` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompensation#inspect)

**Price:** $0.016791 per run in this example (actual price may vary) · **Modes:** sync

List an employer's active job postings that include salary ranges, ordered by highest compensation first. Takes a company board name, direct career page link, or system identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.016791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.016791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompensation#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompensation#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/compensation", "company": "ashby:ramp"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/compensation', {'company': 'ashby:ramp'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/compensation", {
  "company": "ashby:ramp"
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
	result, err := c.Run(ctx, "ats-jobs/compensation", sandbase.Params{
		"company": "ashby:ramp",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/compensation` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ats` | string |  | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse;…  |
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |
| `keyword` | string |  | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name.  |
| `currency` | string |  | Three-letter currency code such as USD, GBP or EUR. salary_benchmarks uses one currency per call, USD by default.  |
| `min_salary` | integer |  | Keep jobs whose top spend is at least this whole number, in the job's own currency, such as 200000.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns open job openings that include disclosed salary figures for a specified employer, sorted in descending order by top compensation. It supports job boards hosted on Ashby and Lever, providing salary minimums, maximums, currency, intervals, and equity details. Pass a company identifier, URL, or ATS prefix to retrieve the listings.

### Use cases

- Track salary ranges and equity offerings across competing firms in specific departments.
- Filter high-paying remote roles from target employers using minimum salary thresholds.
- Audit an organization's compensation disclosure rates across their open positions.
- Aggregate structured compensation data to build real-time salary benchmark tables.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/compensation" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "ashby:ramp"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |
| `ats` | string | No | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse; compensation does not take workable either. |
| `currency` | string | No | Three-letter currency code such as USD, GBP or EUR. salary_benchmarks uses one currency per call, USD by default. |
| `keyword` | string | No | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name. |
| `min_salary` | integer | No | Keep jobs whose top spend is at least this whole number, in the job's own currency, such as 200000. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "compensation",
  "count": 20,
  "next_page_token": "pt1.GfJrpHgpSVBSOnZqwk4-BgRNpukzTuLv7kE7AeLGG8mGboExVV41oZk31LcXlsxLg2eWDf6zfUndaRKMZv0AlgXCs0VaFpzMtokiV9DmlkXfyKXt6Ij_7JeSR8NgGfALWl8M6kW_487l5TmqkkSHx-kk3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ats_jobs",
  "results": [
    {
      "apply_url": "https://jobs.ashbyhq.com/ramp/f9d015d7-d5cb-450b-9936-afd8d1c4f4cc/application",
      "ats": "ashby",
      "collected_at": "2026-12-27T18:12:29+00:00",
      "company": "ramp",
      "company_name": "Ramp",
      "compensation_summary": "$520K – $620K • Offers Equity • Multiple Ranges",
      "department": "Sales",
      "is_remote": true,
      "job_id": "f9d015d7-d5cb-450b-9936-afd8d1c4f4cc",
      "location": "Remote (US)",
      "offers_equity": true,
      "platform": "ats_jobs",
      "rank": 1,
      "salary_currency": "USD",
      "salary_interval": "1 YEAR",
      "salary_max": 620000,
      "salary_min": 580000,
      "title": "Manager, Account Executive, Strategic",
      "total_count": 170,
      "url": "https://jobs.ashbyhq.com/ramp/f9d015d7-d5cb-450b-9936-afd8d1c4f4cc",
      "workplace_type": "remote"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of job listings returned in the current page. |
| `next_page_token` | Opaque token to pass into the next request to fetch the subsequent page of results. |
| `results[].job_id` | Unique identifier for the job posting on the underlying ATS. |
| `results[].title` | Official job title for the position. |
| `results[].salary_min` | Lower bound of the disclosed base salary range. |
| `results[].salary_max` | Upper bound of the disclosed base salary range. |
| `results[].salary_currency` | Three-letter currency code for the listed salary amounts. |
| `results[].salary_interval` | Frequency of the compensation amount, such as annual or hourly. |
| `results[].offers_equity` | Indicates whether the role offers equity or stock options. |

### Notes

- Only Ashby and Lever boards support disclosed compensation; Greenhouse and Workable boards return no salary data.
- Returns up to 20 listings per call, ordered by highest maximum salary first.
- Pagination uses `next_page_token`, which must be passed as `page_token` in subsequent requests without altering other parameters.
- If the target company lists no salary data on their open positions, the `results` array will be empty.

### Pricing

$0.016791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/compensation.json`](../../../catalog/models/ats-jobs/compensation.json) · Store page: https://www.sandbase.ai/model/ats-jobs/compensation
