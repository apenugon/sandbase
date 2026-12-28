# Dice Job Search API: pricing, parameters and code examples

`dice/search` · data API · Dice · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dice.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dice%2Fsearch#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search tech job postings on Dice by keyword, geographic location, and posting recency. Returns matching job listings with titles, companies, compensation ranges, and direct listing URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dice%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dice%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dice/search", "keyword": "data engineer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dice/search', {'keyword': 'data engineer'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dice/search", {
  "keyword": "data engineer"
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
	result, err := c.Run(ctx, "dice/search", sandbase.Params{
		"keyword": "data engineer",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dice/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies the job search term on Dice, such as software developer. Matches tech position job titles and descriptions rather than company IDs or applicant names.  |
| `location` | string |  | Filters job listings by geographic location text, such as New York, NY, defaulting to Remote. The Remote filter applies search location criteria and does not guarantee that an employer accepts international remote…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `posted_date` | string |  | Filters job listings by posting recency: all (default), 24h, 3d, 7d, or 30d. Sets a relative publishing window rather than an application deadline or a YYYY-MM-DD date value.  |

## Details

This endpoint retrieves technology job postings from Dice matching specified search queries. It accepts search keywords, locations, posting age filters, and page limits. Each record includes position details, hiring company names, compensation figures, and remote work statuses.

### Use cases

- Track open data engineering positions across specific metropolitan areas.
- Aggregate salary ranges for software development roles to benchmark tech compensation.
- Filter remote tech jobs posted within the past 24 hours or 7 days.
- Monitor hiring activity and job requirement descriptions from direct-hire employers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dice/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "data engineer"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the job search term on Dice, such as software developer. Matches tech position job titles and descriptions rather than company IDs or applicant names. |
| `location` | string | No | Filters job listings by geographic location text, such as New York, NY, defaulting to Remote. The Remote filter applies search location criteria and does not guarantee that an employer accepts international remote applicants. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `posted_date` | string | No | Filters job listings by posting recency: all (default), 24h, 3d, 7d, or 30d. Sets a relative publishing window rather than an application deadline or a YYYY-MM-DD date value. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.LVG0swG6dIlnWKCw_JmdjAmBPSZ3vE68m0uF1FOoB_ANwv1S-RS-6Rk9A_DNi3zty69GJApi-1PpG-oZzG9Cs3v7RF-IqDLTS3lLTtnCjmwXG6ZDYbxuYEAjcfDZ1g2tdcYIMOldgqJID6NJ7ti_-A5Lj...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dice",
  "results": [
    {
      "company_name": "SAIC",
      "easy_apply": false,
      "employer_type": "Direct Hire",
      "employment_type": "Full-time",
      "id": "7959d67408703c0c3e6347f83f79d7a2",
      "is_remote": false,
      "location": "Washington, District of Columbia, USA",
      "platform": "dice",
      "posted_at": "2026-12-05T06:27:20+00:00",
      "salary": "USD 80,001.00 - 120,000.00 per year",
      "text": "Job ID: 2619705 Location: Washington, DC, US Date Posted: 2026-12-04 Category: Information Technology Subcategory: Data Scientist Schedule: Full-Time Shift: ...",
      "title": "Data Engineer",
      "url": "https://www.dice.com/job-detail/de623da6-0bc5-4d22-8d64-32f6fa5cf2d1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of job listings returned in the current response. |
| `next_page_token` | Cursor string used to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional matching job listings are available. |
| `results[].title` | Job title for the open position. |
| `results[].company_name` | Name of the organization hiring for the role. |
| `results[].location` | Geographic location or city listed for the position. |
| `results[].is_remote` | Boolean flag indicating whether the role supports remote work. |
| `results[].salary` | Reported compensation range or salary details for the role. |
| `results[].posted_at` | Timestamp indicating when the job was posted. |
| `results[].url` | Web address linking directly to the job listing page on Dice. |

### Notes

- Paginate by passing the next_page_token string from the previous response into subsequent requests with matching search parameters.
- The posted_date parameter accepts values of all, 24h, 3d, 7d, or 30d.
- The limit parameter controls the number of results per request, accepting integers from 1 to 100 with a default of 20.
- The location parameter defaults to Remote when not explicitly specified.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dice/search.json`](../../../catalog/models/dice/search.json) · Store page: https://www.sandbase.ai/model/dice/search
