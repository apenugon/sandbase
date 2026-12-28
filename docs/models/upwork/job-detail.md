# Upwork Job Details API: pricing, parameters and code examples

`upwork/job-detail` · data API · Upwork · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/upwork.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=upwork%2Fjob-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get detailed information about a single public Upwork job posting using its URL or job ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=upwork%2Fjob-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=upwork%2Fjob-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upwork/job-detail", "url": "https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upwork/job-detail', {'url': 'https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("upwork/job-detail", {
  "url": "https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/"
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
	result, err := c.Run(ctx, "upwork/job-detail", sandbase.Params{
		"url": "https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/upwork/job-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An Upwork job link for job_detail, such as https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/ (any upwork.com link whose path carries the job ID starting with ~), or the job ID alone, with or without…  |

## Details

This endpoint returns comprehensive data for a specific public Upwork job posting, including project scope, budget or hourly ranges, proposal metrics, and hiring activity. It also delivers client profile information such as location, total spend, rating, and historical hire counts. You provide a full Upwork job link or a standalone job ID.

### Use cases

- Evaluate client hiring patterns and total spending history prior to bidding.
- Track proposal volume, active interviews, and invitation metrics for market research.
- Extract skill tags and experience level requirements to monitor freelance job demand.
- Benchmark minimum and maximum hourly rates across specialized technical occupations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upwork/job-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An Upwork job link for job_detail, such as https://www.upwork.com/freelance-jobs/apply/~022133104508240591145/ (any upwork.com link whose path carries the job ID starting with ~), or the job ID alone, with or without the ~; the id or url of a search row works as it is. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "job_detail",
  "platform": "upwork",
  "results": {
    "budget_currency": "USD",
    "category": "AI & Machine Learning",
    "category_group": "Data Science & Analytics",
    "client_active_hire_count": 0,
    "client_city": null,
    "client_country_code": "IN",
    "client_hire_count": 0,
    "client_industry": null,
    "client_is_enterprise": false,
    "client_jobs_with_hires_count": 0,
    "client_joined_at": "2026-12-16",
    "client_last_active_at": "2026-12-16T18:49:44+00:00",
    "client_location": "India",
    "client_rating": null,
    "client_review_count": 0,
    "client_timezone_label": "Asia/Calcutta (UTC+05:30)",
    "client_total_hours": 0,
    "client_total_spent": 0,
    "collected_at": "2026-12-27T14:57:53+00:00",
    "duration": "More than 6 months",
    "engagement_type": "PART_TIME",
    "experience_level": "IntermediateLevel",
    "hired_count": 0,
    "hourly_rate_max": 30,
    "hourly_rate_min": 7,
    "id": "~022133104508240591145",
    "interviewing_count": 0,
    "invites_sent_count": 0,
    "is_contract_to_hire": false,
    "job_type": "HOURLY",
    "occupation": "Machine Learning",
    "payment_verified": false,
    "persons_to_hire": 1,
    "platform": "upwork",
    "posted_at": "2026-12-16T07:39:44+00:00",
    "preferred_countries": [],
    "project_type_label": "Complex project",
    "proposals": 27,
    "tags": [
      "Python"
    ],
    "text": "I’m looking for a freelancer to help me build and improve AI-related projects using Python. The work will include developing scripts, supporting automation w..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique identifier of the job posting on Upwork, starting with a tilde. |
| `results.title` | The title of the job listing. |
| `results.text` | The full description of the project and work requirements. |
| `results.job_type` | The billing classification of the contract, such as HOURLY or fixed. |
| `results.hourly_rate_min` | The minimum hourly rate offered for the role. |
| `results.hourly_rate_max` | The maximum hourly rate offered for the role. |
| `results.proposals` | The number of proposals submitted by freelancers for this listing. |
| `results.client_total_spent` | The cumulative currency amount spent by the client across all contracts. |
| `results.tags[]` | Skills and technical tags assigned to the job listing. |

### Notes

- Accepts a full Upwork job URL or a raw job ID, formatted with or without the leading tilde.
- Returns an empty result if the requested job is set to private or has been closed.
- Fields not shown on the source job post return as null.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upwork/job-detail.json`](../../../catalog/models/upwork/job-detail.json) · Store page: https://www.sandbase.ai/model/upwork/job-detail
