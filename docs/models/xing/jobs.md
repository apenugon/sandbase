# XING Job Listings API: pricing, parameters and code examples

`xing/jobs` · data API · XING · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xing.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xing%2Fjobs#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search job openings on XING by keywords, location, employment type, discipline, and salary thresholds. Returns detailed job posts with company names, locations, compensation ranges, and listing URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fjobs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xing%2Fjobs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xing/jobs", "keyword": "Data Engineer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xing/jobs', {'keyword': 'Data Engineer'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xing/jobs", {
  "keyword": "Data Engineer"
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
	result, err := c.Run(ctx, "xing/jobs", sandbase.Params{
		"keyword": "Data Engineer",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xing/jobs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `radius` | integer |  | Defines the search radius around location in integer kilometers for the XING jobs action. Defaults to 10; passing 0 is the same as omitting it.  |
| `keyword` | string | yes | Specifies job title or skill keywords for the XING jobs action. This parameter applies to job listings and is distinct from personal profile searches.  |
| `location` | string |  | Sets the target city for the XING jobs action. Explicitly specifying a city is recommended; when omitted, the platform defaults to Berlin rather than the broader DACH region.  |
| `discipline` | string |  | Filters job listings by functional discipline for the XING jobs action. Must be a free-text string matching the category label in the target XING interface language, such as Technology, rather than an arbitrary skill…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `salary_max` | integer |  | Sets the upper annual salary threshold for the XING jobs action in EUR as a non-negative integer, where 0 indicates no maximum limit. Whether amounts are gross or net is not stated; this does not represent monthly…  |
| `salary_min` | integer |  | Sets the lower annual salary threshold for the XING jobs action in EUR as a non-negative integer, where 0 indicates no minimum limit. Hourly rates should not be entered directly into this parameter.  |
| `employment_type` | string |  | Filters XING job listings by employment arrangement. Accepts a single value or array: FULL_TIME, PART_TIME, INTERN, CONTRACTOR, FREELANCE, TEMPORARY, or OTHER. Unrecognized values are ignored.  |

## Details

This endpoint retrieves active job postings from XING matching specific search queries. Users can filter results by role title, city, search radius, functional discipline, contract type, and annual salary limits. Each result includes role metadata, posting timestamps, compensation estimates, and direct URLs to the job page.

### Use cases

- Track software engineering openings across specific German metropolitan areas.
- Monitor salary ranges and compensation benchmarks for specific industry roles.
- Collect fresh employment opportunities for data aggregation into an internal careers board.
- Filter localized vacancies by employment arrangement such as freelance or full-time status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xing/jobs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Data Engineer"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies job title or skill keywords for the XING jobs action. This parameter applies to job listings and is distinct from personal profile searches. |
| `discipline` | string | No | Filters job listings by functional discipline for the XING jobs action. Must be a free-text string matching the category label in the target XING interface language, such as Technology, rather than an arbitrary skill keyword. |
| `employment_type` | string | No | Filters XING job listings by employment arrangement. Accepts a single value or array: FULL_TIME, PART_TIME, INTERN, CONTRACTOR, FREELANCE, TEMPORARY, or OTHER. Unrecognized values are ignored. |
| `location` | string | No | Sets the target city for the XING jobs action. Explicitly specifying a city is recommended; when omitted, the platform defaults to Berlin rather than the broader DACH region. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `radius` | integer | No | Defines the search radius around location in integer kilometers for the XING jobs action. Defaults to 10; passing 0 is the same as omitting it. |
| `salary_max` | integer | No | Sets the upper annual salary threshold for the XING jobs action in EUR as a non-negative integer, where 0 indicates no maximum limit. Whether amounts are gross or net is not stated; this does not represent monthly compensation or API request pricing. |
| `salary_min` | integer | No | Sets the lower annual salary threshold for the XING jobs action in EUR as a non-negative integer, where 0 indicates no minimum limit. Hourly rates should not be entered directly into this parameter. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "jobs",
  "count": 20,
  "next_page_token": "pt1.JWpQ12GmZlYk1tTJtvPcHJxjg40XCVhngzDT4F3WjGnilXIKkCoNuT8hObeoVCAbE5pCbcGKACYj1PddxvCJeQuVhdohUnpOM62dNuMtbCoHNtI1YGmmfuhL3XV81MPPpcb4W4fDSInIMZPj9nb7bDWZS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "xing",
  "results": [
    {
      "company": "StackFuel GmbH",
      "employment_type": "Full-time",
      "id": "159649381.8ff46c",
      "location": "Berlin",
      "platform": "xing",
      "posted_at": "2026-12-25T17:16:13+00:00",
      "salary_currency": "EUR",
      "salary_max": 61500,
      "salary_median": 49000,
      "salary_min": 41000,
      "title": "Quereinsteiger Data Engineer (m/w/d)",
      "url": "https://www.xing.com/jobs/berlin-quereinsteiger-data-engineer-159649381"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of job listings returned in the current response page. |
| `next_page_token` | Opaque token passed to subsequent requests to retrieve the next page of listings. |
| `results[].id` | Unique identifier assigned to the job listing on XING. |
| `results[].title` | Job title or position name advertised by the employer. |
| `results[].company` | Name of the hiring organization or recruiting firm. |
| `results[].location` | City or geographic location where the role is based. |
| `results[].employment_type` | Employment category such as Full-time, Part-time, or Freelance. |
| `results[].posted_at` | Timestamp indicating when the listing was posted, in ISO 8601 format. |
| `results[].salary_median` | Estimated median annual compensation in EUR for the listing. |
| `results[].url` | Direct URL to view the job posting on XING. |

### Notes

- When location is omitted, the search automatically defaults to Berlin.
- Pagination uses page_token; pass next_page_token into subsequent calls with all other parameters kept identical.
- The limit parameter controls the number of items returned, accepting values between 1 and 100 with a default of 20.
- Salary parameters salary_min and salary_max accept non-negative integer values representing annual amounts in EUR.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xing/jobs.json`](../../../catalog/models/xing/jobs.json) · Store page: https://www.sandbase.ai/model/xing/jobs
