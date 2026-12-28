# Upwork Freelancer Search API: pricing, parameters and code examples

`upwork/freelancers` · data API · Upwork · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/upwork.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=upwork%2Ffreelancers#inspect)

**Price:** $0.002084–$0.04168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Upwork freelancer profiles by keyword, continent, and rating status. Returns profile summaries, hourly rates, skills, earnings, and completed job metrics.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=200 | 0.04168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=upwork%2Ffreelancers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=upwork%2Ffreelancers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upwork/freelancers", "keyword": "web scraping"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upwork/freelancers', {'keyword': 'web scraping'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("upwork/freelancers", {
  "keyword": "web scraping"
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
	result, err := c.Run(ctx, "upwork/freelancers", sandbase.Params{
		"keyword": "web scraping",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/upwork/freelancers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. default `10`; range 1–200 |
| `region` | string |  | Filters talent by continent: africa, americas, asia, europe, or oceania. It accepts continent names, not country codes such as US.  |
| `keyword` | string | yes | Searches for outsourcing jobs in search and talent in freelancers. The same skill term maps to client demand and freelancer profiles across the two actions.  |
| `top_rated` | string |  | Boolean value (true or false) that defaults to no filter and controls whether the freelancers action returns only Top Rated talent. Do not pass the string "false", because non-empty strings evaluate to true.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves Upwork freelancer profiles matching a specified keyword query. You can filter results by geographic region and Top Rated status, while adjusting page limits up to 200 items. Returned records include hourly rates, skills lists, success metrics, and total historical earnings.

### Use cases

- Identify contractors with specific technical skills and high job success ratings.
- Benchmark regional hourly rates for freelance talent across continents.
- Analyze total earnings and job completion volumes for specific skill categories.
- Discover qualified freelance candidates for specialized projects.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upwork/freelancers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "web scraping"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Searches for outsourcing jobs in search and talent in freelancers. The same skill term maps to client demand and freelancer profiles across the two actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `region` | string | No | Filters talent by continent: africa, americas, asia, europe, or oceania. It accepts continent names, not country codes such as US. |
| `top_rated` | string | No | Boolean value (true or false) that defaults to no filter and controls whether the freelancers action returns only Top Rated talent. Do not pass the string "false", because non-empty strings evaluate to true. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "freelancers",
  "count": 10,
  "next_page_token": "pt1.b14NQJEMczJsARkDeV8xEZa-CKfF95jRkp_uO5t_AUHsRxDIZyAYzCdX4WDlfTTSnPyP3VzmRAzfXzpaeKQ9iWCgte0riVY9d9r2EsTxu7ZdiYxPwbRQBx0B6LHq3J7yMjHJ9hrb19SDH75fZUWRp2W2Y...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "upwork",
  "results": [
    {
      "currency": "USD",
      "hourly_rate": 7,
      "id": "https://www.upwork.com/freelancers/~01a2a69bdd9ba1025b",
      "image_url": "https://www.upwork.com/profile-portraits/c1r50Q8zD2_omKjj90L-bfxVtHuu0WvEFfO7PWLgI1kMmqGf4-cBCwBfdCjDi4byMj",
      "is_top_rated": true,
      "is_top_rated_plus": false,
      "job_success_score": 1,
      "location": "Bahawalpur, PB, Pakistan",
      "name": "Muhammad F.",
      "platform": "upwork",
      "skills": [
        "Web Scraping"
      ],
      "text": "Hey! Are you looking for someone to scrape data to add value to your business through data scraping, data extraction, and web scraping solutions?🚀 Don't worr...",
      "timezone": "UTC+05:00 Islamabad, Karachi",
      "title": "Data Scraping and Data Extraction through Web Scraping | Web scraper",
      "total_earnings": 44391.55,
      "total_fixed_jobs": 229,
      "total_hourly_jobs": 63,
      "total_hours": 1619.17,
      "total_jobs": 292,
      "url": "https://www.upwork.com/freelancers/~01a2a69bdd9ba1025b"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string passed to retrieve the subsequent page of search results. |
| `results[].name` | Freelancer name and last initial. |
| `results[].title` | Professional headline displayed on the freelancer profile. |
| `results[].hourly_rate` | Base hourly rate charged by the freelancer. |
| `results[].job_success_score` | Proportion representing client satisfaction and successful contract outcomes. |
| `results[].skills[]` | Skill or tool tagged on the freelancer profile. |
| `results[].total_earnings` | Cumulative earnings accumulated by the contractor across completed contracts. |
| `results[].total_jobs` | Total count of fixed-price and hourly jobs completed by the freelancer. |

### Notes

- Pass the next_page_token value into subsequent requests without altering other parameters to paginate through results.
- The region parameter accepts continent names such as africa, americas, asia, europe, or oceania instead of country codes.
- Set the limit parameter between 1 and 200 to control the count of profiles returned per page.
- Fields such as region, is_vetted, and is_available may be absent from profile objects on some responses.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upwork/freelancers.json`](../../../catalog/models/upwork/freelancers.json) · Store page: https://www.sandbase.ai/model/upwork/freelancers
