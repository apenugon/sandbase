# ATS Job Boards Employer Comparison API: pricing, parameters and code examples

`ats-jobs/compare-companies` · data API · ATS Job Boards · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ats-job-boards.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ats-jobs%2Fcompare-companies#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Compare hiring activity across up to eight employers by viewing open role counts, remote work ratios, salary transparency rates, and top locations. Filter by pre-selected industry categories or provide specific employer career board identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompare-companies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ats-jobs%2Fcompare-companies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-jobs/compare-companies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ats-jobs/compare-companies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ats-jobs/compare-companies", {});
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
	result, err := c.Run(ctx, "ats-jobs/compare-companies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ats-jobs/compare-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `sort_by` | string |  | Order: open_jobs (default), remote_ratio or compensation; compare_companies also takes input_order, and hiring_leaderboard takes recent_30d.  |
| `category` | string |  | Industry: ai, fintech, cloud_infra, saas_dev, consumer_social or biotech_autonomy. Reads well-known employers of that industry; the default is ai, or all of them in employers. salary_benchmarks takes only ai, fintech,…  |
| `companies` | string |  | Employers to read, as an array or a comma-separated string of up to 6, or 8 in compare_companies, such as greenhouse:stripe,ashby:linear; board links work too. A name without a system is read as Greenhouse. Leave out…  |

## Details

This endpoint delivers side-by-side hiring metrics for up to eight employers across systems including Greenhouse, Lever, Ashby, and Workable. You can supply an explicit list of company board handles or select an industry category such as AI or fintech. The output reports open role volume, remote distribution, primary locations, and salary disclosure metrics where supported.

### Use cases

- Benchmark remote work flexibility between competing tech firms.
- Track active hiring volume across leading enterprise software companies.
- Evaluate salary disclosure frequency among companies using modern career boards.
- Identify primary hiring locations and active departments across target competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ats-jobs/compare-companies" \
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
| `sort_by` | string | No | Order: open_jobs (default), remote_ratio or compensation; compare_companies also takes input_order, and hiring_leaderboard takes recent_30d. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "compare_companies",
  "count": 8,
  "platform": "ats_jobs",
  "results": [
    {
      "ats": "greenhouse",
      "board_url": "https://boards.greenhouse.io/anthropic",
      "collected_at": "2026-12-27T18:12:33+00:00",
      "company": "anthropic",
      "company_name": "Anthropic",
      "newest_job_at": "2026-12-26T16:01:37-05:00",
      "open_job_count": 738,
      "platform": "ats_jobs",
      "rank": 1,
      "remote_job_count": 62,
      "remote_ratio_pct": 8.4,
      "top_location": "San Francisco, CA | New York City, NY"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of employers returned in the comparison response. |
| `results[].company_name` | The formal name of the employer. |
| `results[].ats` | The applicant tracking system hosting the career board, such as Greenhouse or Ashby. |
| `results[].open_job_count` | The total number of currently active job listings on the board. |
| `results[].remote_ratio_pct` | The percentage of active job listings that allow remote work. |
| `results[].compensation_disclosure_pct` | The percentage of active job listings that include salary ranges. |
| `results[].top_location` | The primary geographic location with the highest concentration of open roles. |
| `results[].top_department` | The company department with the highest number of active listings. |
| `results[].newest_job_at` | The timestamp indicating when the most recent role was listed. |

### Notes

- Up to 8 companies can be supplied in the companies parameter using board links or system prefixes like greenhouse:stripe or ashby:linear.
- Omitting the companies parameter returns leading employers from the selected or default industry category.
- Greenhouse listings omit department and salary disclosure metrics, and Workable listings omit salary disclosure metrics.
- Career boards that cannot be located are excluded from the output.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ats-jobs/compare-companies.json`](../../../catalog/models/ats-jobs/compare-companies.json) · Store page: https://www.sandbase.ai/model/ats-jobs/compare-companies
