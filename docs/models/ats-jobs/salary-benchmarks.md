# ATS Job Boards Salary Benchmarks API: pricing, parameters and code examples

`ats-jobs/salary-benchmarks` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fsalary-benchmarks#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List annual compensation metrics grouped by department or company from active career site listings. Filter by industry category, specific employers, keywords, or minimum sample sizes.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fsalary-benchmarks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fsalary-benchmarks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/salary-benchmarks"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/salary-benchmarks', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/salary-benchmarks", {});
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
	result, err := c.Run(ctx, "ats-jobs/salary-benchmarks", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/salary-benchmarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string |  | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name.  |
| `category` | string |  | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech,…  |
| `currency` | string |  | Three-letter currency code such as USD, GBP or EUR. salary_benchmarks uses one currency per call, USD by default.  |
| `group_by` | string |  | What to group by: department (default) or company.  |
| `companies` | string |  | Employers to read, as an array or a comma-separated string of up to 6, or 8 in compare_companies, such as greenhouse:stripe,ashby:linear; board links work too. A name without a system is read as Greenhouse. Leave out…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `min_samples` | integer |  | Smallest number of jobs with published spend a group needs, 1 to 1000. The default is 1.  |

## Details

This endpoint returns aggregated salary statistics, including minimum, median, maximum, and percentile figures, derived from active job listings. Queries can group data by department or company across specific employers or predefined industry categories. Results return one currency per request, defaulting to USD.

### Use cases

- Analyze salary percentiles across departments to calibrate hiring compensation bands.
- Compare baseline and top-end compensation between select technology employers.
- Track the frequency of equity grants across specialized technical departments.
- Inspect compensation metrics for specific job titles matching targeted keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/salary-benchmarks" \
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
| `currency` | string | No | Three-letter currency code such as USD, GBP or EUR. salary_benchmarks uses one currency per call, USD by default. |
| `group_by` | string | No | What to group by: department (default) or company. |
| `keyword` | string | No | Words to match, up to 100 characters, taken literally: intern also finds International. Jobs are matched on title, department and location; employers matches the employer name. |
| `min_samples` | integer | No | Smallest number of jobs with published spend a group needs, 1 to 1000. The default is 1. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "salary_benchmarks",
  "count": 30,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "ats_jobs",
  "results": [
    {
      "collected_at": "2026-12-27T18:12:34+00:00",
      "currency": "USD",
      "equity_offer_count": 18,
      "group_by": "department",
      "group_key": "Sales",
      "platform": "ats_jobs",
      "rank": 1,
      "salary_max": 450000,
      "salary_median": 215000,
      "salary_min": 150000,
      "salary_p25": 201250,
      "salary_p75": 320000,
      "sample_count": 18,
      "sample_titles": [
        "Enterprise Account Executive"
      ],
      "total_count": 30
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].group_key` | Name of the department or company that defines this aggregated cohort. |
| `results[].currency` | Three-letter currency code for the compensation values in this record. |
| `results[].salary_min` | Lowest annual salary found among listings in the sample group. |
| `results[].salary_median` | Median annual salary calculated using the midpoints of job salary ranges in the group. |
| `results[].salary_max` | Highest annual salary found among listings in the sample group. |
| `results[].sample_count` | Number of job listings with disclosed compensation included in the metrics. |
| `results[].equity_offer_count` | Number of job listings in the group that mention equity offerings. |
| `results[].sample_titles[]` | Representative job titles included within the aggregation cohort. |

### Notes

- Target specific employers by passing up to 6 entries formatted as ats:name (for example, ashby:linear) or direct career board links.
- If no employers are specified, the endpoint samples up to 6 well-known companies in the selected category, defaulting to ai.
- Only listings hosted on Ashby and Lever provide disclosed compensation data.
- Pagination uses next_page_token, which must be passed as page_token in subsequent calls.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/salary-benchmarks.json`](../../../catalog/models/ats-jobs/salary-benchmarks.json) · Store page: https://www.sandbase.ai/model/ats-jobs/salary-benchmarks
