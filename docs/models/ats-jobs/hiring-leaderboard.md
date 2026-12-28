# ATS Job Boards Hiring Leaderboard API: pricing, parameters and code examples

`ats-jobs/hiring-leaderboard` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fhiring-leaderboard#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List leading employers within an industry sector ranked by active listings, remote work percentages, or recent posting activity.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.045 |
| limit=8 | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045 * Math.ceil(Math.min(8.0, Math.max(1.0, (params.limit ?? 8) * 1.0)) / 8.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fhiring-leaderboard#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fhiring-leaderboard#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/hiring-leaderboard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/hiring-leaderboard', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/hiring-leaderboard", {});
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
	result, err := c.Run(ctx, "ats-jobs/hiring-leaderboard", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/hiring-leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 8 (default 8). Billed per block of 8 rows. default `8`; range 1–8 |
| `sort_by` | string |  | Order: open_jobs (default), remote_ratio or compensation; compare_companies also takes input_order, and hiring_leaderboard takes recent_30d.  |
| `category` | string |  | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech,…  |

## Details

This endpoint returns a ranked list of up to eight employers in a designated category based on hiring metrics. Results can be ordered by total active roles, proportion of remote listings, recent additions, or salary disclosures. It accepts optional parameters for industry sector, sort criteria, and row limits.

### Use cases

- Identify rapidly expanding companies in a sector by tracking listings added in the last 30 days.
- Benchmark an organization's remote hiring percentage against industry competitors.
- Track employers with the highest frequency of salary disclosures on public listings.
- Monitor total open positions across major technology and software firms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/hiring-leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech, saas_dev and biotech_autonomy. |
| `sort_by` | string | No | Order: open_jobs (default), remote_ratio or compensation; compare_companies also takes input_order, and hiring_leaderboard takes recent_30d. |
| `limit` | integer | No | Rows to return, 1 to 8 (default 8). Billed per block of 8 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hiring_leaderboard",
  "count": 8,
  "platform": "ats_jobs",
  "results": [
    {
      "ats": "ashby",
      "board_url": "https://jobs.ashbyhq.com/openai",
      "category": "ai",
      "collected_at": "2026-12-27T18:12:34+00:00",
      "company": "openai",
      "company_name": "OpenAI",
      "compensation_disclosed_count": 656,
      "compensation_disclosure_pct": 74.72,
      "hq_country": "US",
      "open_job_count": 878,
      "platform": "ats_jobs",
      "posted_last_30d": 229,
      "rank": 1,
      "remote_job_count": 641,
      "remote_ratio_pct": 73.01,
      "top_department": "Go To Market"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].company_name` | The standard name of the hiring organization. |
| `results[].ats` | The applicant tracking system hosting the career board, such as Ashby or Greenhouse. |
| `results[].board_url` | The web address of the organization's public career page. |
| `results[].open_job_count` | The total count of active job listings. |
| `results[].posted_last_30d` | The number of listings added or modified within the preceding 30 days. |
| `results[].remote_ratio_pct` | The percentage of active listings classified as remote. |
| `results[].compensation_disclosed_count` | The number of active listings that state salary or wage figures. |
| `results[].rank` | The numerical standing of the employer according to the selected sort criteria. |

### Notes

- Supported categories include ai, fintech, cloud_infra, saas_dev, consumer_social, and biotech_autonomy.
- The limit parameter accepts an integer between 1 and 8, defaulting to 8.
- Sort options include open_jobs, remote_ratio, compensation, and recent_30d.
- Greenhouse and Workable career boards do not list salary information and place last when sorting by compensation.

### Pricing

$0.045 per block of 8 rows: the default 8 rows cost $0.045, up to 8 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/hiring-leaderboard.json`](../../../catalog/models/ats-jobs/hiring-leaderboard.json) · Store page: https://www.sandbase.ai/model/ats-jobs/hiring-leaderboard
