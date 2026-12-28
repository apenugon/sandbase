# ATS Job Boards Company Hiring Overview API: pricing, parameters and code examples

`ats-jobs/company-stats` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompany-stats#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get hiring statistics and aggregate recruitment metrics for a specific employer using their career board identifier or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompany-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompany-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/company-stats", "company": "ashby:openai"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/company-stats', {'company': 'ashby:openai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/company-stats", {
  "company": "ashby:openai"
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
	result, err := c.Run(ctx, "ats-jobs/company-stats", sandbase.Params{
		"company": "ashby:openai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/company-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ats` | string |  | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse;…  |
| `company` | string | yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first.  |

## Details

This endpoint returns aggregated recruitment metrics for a company, including active listing totals, recent posting volume, remote work distribution, and top departments and locations. It accepts a company board slug, formatted identifier, or direct career page URL, along with an optional applicant tracking system name.

### Use cases

- Benchmark an organization's active recruitment velocity against competitors over 7-day and 30-day windows.
- Analyze geographic distribution and remote work ratios across an employer's open roles.
- Assess compensation disclosure compliance rates across public job listings.
- Track department-level headcount expansion across target companies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/company-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company": "ashby:openai"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company` | string | Yes | The employer's board name such as stripe, a system and name such as ashby:linear, or a board link such as https://jobs.ashbyhq.com/linear. Not sure which system? Call detect_ats first. |
| `ats` | string | No | Hiring system: greenhouse, lever, ashby or workable. Not needed when company is a link or already names the system. The default is greenhouse, or ashby in compensation and departments, which do not take greenhouse; compensation does not take workable either. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_stats",
  "platform": "ats_jobs",
  "results": {
    "ats": "ashby",
    "board_url": "https://jobs.ashbyhq.com/openai",
    "collected_at": "2026-12-27T18:12:28+00:00",
    "company": "openai",
    "company_name": "OpenAI",
    "compensation_disclosed_count": 656,
    "compensation_disclosure_pct": 74.72,
    "department_count": 32,
    "hybrid_job_count": 0,
    "location_count": 29,
    "newest_job_at": "2026-12-24T20:51:28.100000+00:00",
    "onsite_job_count": 237,
    "open_job_count": 878,
    "platform": "ats_jobs",
    "posted_last_30d": 229,
    "posted_last_7d": 21,
    "remote_job_count": 641,
    "remote_ratio_pct": 73.01,
    "top_departments": [
      {
        "job_count": 235,
        "name": "Go To Market",
        "share_pct": 26.77
      }
    ],
    "top_locations": [
      {
        "job_count": 532,
        "name": "San Francisco",
        "share_pct": 60.59
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.company_name` | The official name of the organization. |
| `results.open_job_count` | The total count of active job listings currently open. |
| `results.posted_last_7d` | The number of positions listed within the past seven days. |
| `results.posted_last_30d` | The number of positions listed within the past 30 days. |
| `results.remote_ratio_pct` | The percentage of active positions classified as remote. |
| `results.compensation_disclosure_pct` | The percentage of active listings displaying salary or compensation details. |
| `results.top_departments[].name` | The name of an active department at the organization. |
| `results.top_departments[].job_count` | The number of open positions categorized under the department. |
| `results.top_locations[].name` | The geographic location name for open positions. |

### Notes

- The company parameter accepts a board slug, a system-prefixed string such as ashby:linear, or a full board URL.
- Greenhouse boards omit department, hybrid, onsite, and compensation totals, while Workable boards omit hybrid, onsite, and compensation totals.
- When the applicant tracking system is not specified in the company parameter or URL, the ats parameter defaults to greenhouse.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/company-stats.json`](../../../catalog/models/ats-jobs/company-stats.json) · Store page: https://www.sandbase.ai/model/ats-jobs/company-stats
