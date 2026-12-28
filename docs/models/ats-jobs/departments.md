# ATS Job Boards Openings by Department API: pricing, parameters and code examples

`ats-jobs/departments` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fdepartments#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List an employer's open job positions grouped and ranked by department using their career site identifier or URL. Returns department totals, remote counts, percentage shares, and sample titles.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fdepartments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fdepartments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/departments", "company": "ashby:notion"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/departments', {'company': 'ashby:notion'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/departments", {
  "company": "ashby:notion"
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
	result, err := c.Run(ctx, "ats-jobs/departments", sandbase.Params{
		"company": "ashby:notion",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/departments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ats` | string |  | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse;…  |
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns department-level job breakdowns for a given company, ordered from largest to smallest department by open role count. It provides metrics such as total openings, remote counts, departmental share, and sample job titles. Requests require a company board name, formatted system-and-name string, or career page URL.

### Use cases

- Analyze which business units a company is actively expanding.
- Benchmark remote hiring ratios across engineering and sales divisions.
- Examine departmental hiring distribution to gauge company priorities.
- Inspect sample job titles within specific teams to evaluate organizational structure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/departments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "ashby:notion"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |
| `ats` | string | No | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse; compensation does not take workable either. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "departments",
  "count": 16,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "ats_jobs",
  "results": [
    {
      "ats": "ashby",
      "collected_at": "2026-12-27T18:12:29+00:00",
      "company": "notion",
      "department": "Sales",
      "open_job_count": 68,
      "platform": "ats_jobs",
      "rank": 1,
      "remote_job_count": 27,
      "sample_titles": [
        "Enterprise Business Development Representative"
      ],
      "share_pct": 39.08,
      "total_count": 16
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of department groups returned in the current response. |
| `pagination.has_more` | Indicates whether additional pages of department data are available. |
| `results[].department` | The name of the department or organizational division. |
| `results[].rank` | The rank of the department sorted by open job volume in descending order. |
| `results[].open_job_count` | The total number of active job listings currently open in this department. |
| `results[].remote_job_count` | The number of active job openings in this department marked as remote. |
| `results[].share_pct` | The percentage of the company's total active job openings belonging to this department. |
| `results[].sample_titles[]` | A sample list of active job titles available within this department. |

### Notes

- The company parameter accepts a standalone slug, an ats:name pair like ashby:notion, or a full career page URL.
- Supported hiring systems are Ashby (default), Lever, and Workable; Greenhouse boards are not supported on this endpoint.
- Responses contain up to 50 departments per page, and subsequent pages require passing next_page_token into page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/departments.json`](../../../catalog/models/ats-jobs/departments.json) · Store page: https://www.sandbase.ai/model/ats-jobs/departments
