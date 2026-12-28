# SEEK Jobs by Employer API: pricing, parameters and code examples

`seek/company-jobs` · data API · SEEK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/seek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=seek%2Fcompany-jobs#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List active job openings for a specific employer on SEEK using their numeric advertiser ID. Retrieve position details, compensation ranges, and employment terms filtered by country market.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fcompany-jobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fcompany-jobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seek/company-jobs", "advertiser_id": "39631435"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('seek/company-jobs', {'advertiser_id': '39631435'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("seek/company-jobs", {
  "advertiser_id": "39631435"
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
	result, err := c.Run(ctx, "seek/company-jobs", sandbase.Params{
		"advertiser_id": "39631435",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/seek/company-jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | relevance (default) or newest.  |
| `country` | string |  | The employer's market, as a full lowercase name: australia (default), new zealand, hongkong, indonesia, malaysia, philippines, singapore or thailand. The wrong market returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `advertiser_id` | string | yes | The employer's numeric ID, the advertiser_id on search or job_detail rows.  |

## Details

This endpoint returns open job listings posted by a single employer on SEEK. It requires the employer's numeric advertiser ID and accepts an optional country parameter to match specific regional markets. Responses include job titles, locations, compensation details, and short summaries.

### Use cases

- Track open positions at target companies for recruitment and talent mapping.
- Monitor competitor hiring activity across specific regional markets.
- Aggregate an organization's active vacancies into internal career dashboards.
- Audit salary ranges and work arrangements across an employer's job listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/seek/company-jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"advertiser_id": "39631435"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `advertiser_id` | string | Yes | The employer's numeric ID, the advertiser_id on search or job_detail rows. |
| `country` | string | No | The employer's market, as a full lowercase name: australia (default), new zealand, hongkong, indonesia, malaysia, philippines, singapore or thailand. The wrong market returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | relevance (default) or newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_jobs",
  "count": 1,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "seek",
  "results": [
    {
      "advertiser_id": "39631435",
      "apply_url": "https://www.seek.com.au/job/96529607/apply",
      "category": "Information & Communication Technology",
      "company_name": "Daitum Pty Ltd",
      "country_code": "AU",
      "employment_type": "Full time",
      "id": "96529607",
      "is_featured": false,
      "location": "Adelaide SA",
      "platform": "seek",
      "posted_at": "2026-12-17T06:12:35+00:00",
      "salary": "$70,000 – $95,000 + equity",
      "salary_currency": "AUD",
      "salary_max": 95000,
      "salary_min": 70000,
      "subcategory": "Engineering - Software",
      "text": "Grow your career with innovative software solutions. Competitive pay, Employee Share Options and incentive schemes.",
      "title": "Software Engineer",
      "total_count": 1,
      "url": "https://www.seek.com.au/job/96529607",
      "work_arrangement": "Remote"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of job listings returned in the current page. |
| `next_page_token` | Token to fetch the next page of results, or null if no further pages exist. |
| `pagination.has_more` | Indicates whether additional pages of job listings are available. |
| `results[].id` | Unique identifier for the job listing. |
| `results[].title` | Job title of the open position. |
| `results[].company_name` | Name of the hiring employer. |
| `results[].location` | City, state, or regional location for the role. |
| `results[].salary` | Text description of the salary range and compensation structure. |
| `results[].text` | Short summary description of the job opening. |

### Notes

- Obtain advertiser_id from job search or job detail responses and provide the matching country value.
- Selecting a country market that does not match the employer's listings returns an empty result set.
- Paginate through listings by passing next_page_token as page_token in the next request while keeping other parameters identical.
- Each page returns up to 20 job listings.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/seek/company-jobs.json`](../../../catalog/models/seek/company-jobs.json) · Store page: https://www.sandbase.ai/model/seek/company-jobs
