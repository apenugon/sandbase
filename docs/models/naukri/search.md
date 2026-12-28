# Naukri Job Search API: pricing, parameters and code examples

`naukri/search` · data API · Naukri · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naukri.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naukri%2Fsearch#inspect)

**Price:** $0.002084–$0.008336 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search job listings on Naukri using keywords. Returns matching job postings with company names, locations, experience requirements, salaries, and listing URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=50 | 0.002084 |
| limit=200 | 0.008336 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naukri%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naukri%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naukri/search", "keyword": "python developer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naukri/search', {'keyword': 'python developer'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naukri/search", {
  "keyword": "python developer"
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
	result, err := c.Run(ctx, "naukri/search", sandbase.Params{
		"keyword": "python developer",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naukri/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 50). Billed per block of 50 rows. default `50`; range 1–200 |
| `keyword` | string | yes | Specifies job search keywords (such as Python developer) for querying open roles in search, rather than accepting company IDs.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves active job postings from Naukri matching specified search terms. It takes a keyword query alongside pagination parameters to browse open roles. The output provides job metadata, company profiles, experience brackets, and direct listing links.

### Use cases

- Track open software engineering vacancies across different cities in India.
- Collect required experience ranges and salary disclosures for compensation benchmarking.
- Monitor competitor hiring trends across specific job functions.
- Aggregate job postings for specific technical skills into recruitment dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naukri/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "python developer"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies job search keywords (such as Python developer) for querying open roles in search, rather than accepting company IDs. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 50,
  "next_page_token": "pt1.tIlyQBY_eAo5ffxNRBeSZCZhOdL33NoF_qEHME6ffoPfL5sT7vWtjwWYB6oAtAtlxxh3XH4P6N6o3XA4l8dZLxjDkziql_76P4kOWOHttKH3vQ2RdphYRgJqq8AfejxsJ9VkRF1Qakn8MTZmEVxlhb1-d...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "naukri",
  "results": [
    {
      "company_name": "Knowledgesprint Technologies",
      "currency": "INR",
      "experience": "0-3 Yrs",
      "id": "211226505452",
      "location": "Hyderabad",
      "platform": "naukri",
      "posted_at": "2026-12-21T12:11:15+00:00",
      "salary": "Not disclosed",
      "text": "Strong understanding of software development principles and methodologies.  . Hands-on experience with relational databases such as MySQL or PostgreSQL<br><b...",
      "title": "Python Developer",
      "url": "https://www.naukri.com/job-listings-python-developer-knowledgesprint-technologies-india-pvt-ltd-hyderabad-0-to-3-years-211226505452"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier assigned to the job listing. |
| `results[].title` | The job title of the position. |
| `results[].company_name` | The name of the hiring organization. |
| `results[].location` | The city or geographic location where the role is based. |
| `results[].experience` | The required candidate experience range in years. |
| `results[].salary` | The stated compensation or salary disclosure status. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the role was posted. |
| `results[].url` | The direct web address to the job post on Naukri. |
| `next_page_token` | The token required to retrieve the subsequent page of results. |

### Notes

- Configure limit between 1 and 200 items per call, which defaults to 50.
- To access subsequent pages, pass the returned next_page_token while keeping the keyword unchanged.
- Page tokens remain valid for 24 hours, and the final page omits next_page_token.

### Pricing

$0.002084 per block of 50 rows: the default 50 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naukri/search.json`](../../../catalog/models/naukri/search.json) · Store page: https://www.sandbase.ai/model/naukri/search
