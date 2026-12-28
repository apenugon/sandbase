# SEEK Job Postings Search API: pricing, parameters and code examples

`seek/search` · data API · SEEK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/seek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=seek%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search job listings across supported SEEK regional markets using keywords and location filters. Returns posting details, compensation ranges, employer names, and role descriptions.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seek/search", "keyword": "data analyst"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('seek/search', {'keyword': 'data analyst'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("seek/search", {
  "keyword": "data analyst"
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
	result, err := c.Run(ctx, "seek/search", sandbase.Params{
		"keyword": "data analyst",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/seek/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts job search results. Allowed values are relevance (keyword match) and newest (posting date). Sorting by salary is not supported.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `country` | string |  | Selects the job market using the full lowercase country name. Allowed values are australia (default), new zealand, hongkong, indonesia, malaysia, philippines, singapore, and thailand. NZ is not read as New Zealand;…  |
| `keyword` | string | yes | Specifies job search keywords (e.g., software engineer) for SEEK search. Used in combination with location to target postings; does not query company profiles.  |
| `location` | string |  | Specifies a city or region within the selected market, such as Sydney NSW. This is not a country code replacement for country.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API retrieves job listings from SEEK across countries such as Australia, New Zealand, and parts of Asia. It accepts search keywords, locations, and country identifiers to filter roles. Responses provide job titles, employer information, salary breakdowns, applicant estimates, and full or summary job text.

### Use cases

- Track regional labor market demand and salary benchmarks for specific job titles.
- Aggregate employment opportunities into niche job boards or recruitment feeds.
- Analyze employer hiring activity across Australia and Southeast Asian markets.
- Monitor applicant counts to evaluate role competition across industry categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/seek/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "data analyst"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies job search keywords (e.g., software engineer) for SEEK search. Used in combination with location to target postings; does not query company profiles. |
| `country` | string | No | Selects the job market using the full lowercase country name. Allowed values are australia (default), new zealand, hongkong, indonesia, malaysia, philippines, singapore, and thailand. NZ is not read as New Zealand; record new zealand. Results for markets other than Australia and New Zealand may be incomplete. Rows carry no country field, so check location and the job link. |
| `location` | string | No | Specifies a city or region within the selected market, such as Sydney NSW. This is not a country code replacement for country. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts job search results. Allowed values are relevance (keyword match) and newest (posting date). Sorting by salary is not supported. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.EhV8k7cqKH15P7DZZJ_Zf1kz1efsYe50SSHZ-peIJ4EUFu5oqONHUo9Z78cllz2m0krI90gDEpcRQb4QCwL-EpCDv2WRS1JRvRroib-hElaacrYDhR0GqH5e0eWQ9sIkBwVrgtJhAE0QAn4R5UhBn0ygQ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "seek",
  "results": [
    {
      "advertiser_id": "62896064",
      "applicant_count": 267,
      "apply_url": "https://www.seek.com.au/job/96612309/apply",
      "category": "Information & Communication Technology",
      "company_name": "Hellios Information Pty",
      "country_code": "AU",
      "employment_type": "Full time",
      "highlights": [
        "25 days holiday per year + statutory holidays"
      ],
      "id": "96612309",
      "is_verified": true,
      "location": "Brisbane QLD",
      "platform": "seek",
      "posted_at": "2026-12-22T09:20:14+00:00",
      "salary": "$95,000 – $105,000 per year + superannuation",
      "salary_currency": "AUD",
      "salary_max": 105000,
      "salary_min": 95000,
      "salary_period": "year",
      "subcategory": "Business/Systems Analysts",
      "text": "Data Analyst\n\nJob title: Data Analyst  \nLocation: Murarrie, Brisbane, Australia\nReporting to: Senior Business Analyst\nJob summary: Responsibility for develop...",
      "title": "Data Analyst",
      "url": "https://www.seek.com.au/job/96612309",
      "work_arrangement": "Hybrid"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Job title for the posting. |
| `results[].company_name` | Name of the hiring organization or recruitment agency. |
| `results[].location` | City or regional location specified for the position. |
| `results[].applicant_count` | Reported number of applicants for the role, which can be up to two days old. |
| `results[].salary` | Raw salary or compensation text provided in the listing. |
| `results[].salary_min` | Minimum annual or periodic salary parsed as a numeric value. |
| `results[].text` | Full job description, or a short summary when the full description is not retrieved in time. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the job listing appeared. |
| `next_page_token` | Pagination token passed in subsequent requests to retrieve the next page of results. |

### Notes

- The country parameter requires the full lowercase name, such as 'new zealand' or 'australia', rather than country codes.
- Pagination requires passing next_page_token into page_token on subsequent requests with all other parameters unchanged; tokens expire after 24 hours.
- Results per request can range from 1 to 200, defaulting to 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/seek/search.json`](../../../catalog/models/seek/search.json) · Store page: https://www.sandbase.ai/model/seek/search
