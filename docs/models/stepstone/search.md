# StepStone Job Search API: pricing, parameters and code examples

`stepstone/search` · data API · StepStone · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/stepstone.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=stepstone%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search job listings on StepStone by job title or skill keyword and optional location. Returns matching postings with company names, locations, posting dates, and listing links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=stepstone%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=stepstone%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stepstone/search", "keyword": "Softwareentwickler"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stepstone/search', {'keyword': 'Softwareentwickler'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("stepstone/search", {
  "keyword": "Softwareentwickler"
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
	result, err := c.Run(ctx, "stepstone/search", sandbase.Params{
		"keyword": "Softwareentwickler",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/stepstone/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `domain` | string |  | Selects the StepStone site: stepstone.de, stepstone.at, stepstone.be, or stepstone.nl (default stepstone.de). Search mainly covers the German site, so passing another domain does not guarantee a switch of country.  |
| `keyword` | string | yes | Specifies the job title or skill keyword (such as Softwareentwickler) to query against StepStone listings. It searches stepstone.de by default; see domain for the site. This action does not query targeted employer…  |
| `location` | string |  | City or region filter for job queries; it is not guaranteed to filter results strictly by location.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint queries StepStone for job postings matching a specified keyword such as a title or skill. Users can optionally filter by location and country domain, with results returned across paginated batches. Each record contains core job details including the posting company, position title, listing ID, and direct URL.

### Use cases

- Track hiring trends and active job openings for specific roles across German-speaking regions.
- Aggregate regional employment opportunities by pairing target job titles with city names.
- Monitor new openings posted by competing employers in specialized technical fields.
- Feed live job listing links and descriptions into external career dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stepstone/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Softwareentwickler"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the job title or skill keyword (such as Softwareentwickler) to query against StepStone listings. It searches stepstone.de by default; see domain for the site. This action does not query targeted employer profile details. |
| `domain` | string | No | Selects the StepStone site: stepstone.de, stepstone.at, stepstone.be, or stepstone.nl (default stepstone.de). Search mainly covers the German site, so passing another domain does not guarantee a switch of country. |
| `location` | string | No | City or region filter for job queries; it is not guaranteed to filter results strictly by location. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.J3_U4kh9hRZx8F985Q4Kmem-OWpvBUu3MpHkHoSAe1RnheudSnb8SyKQaMdbGTRLtYwRShIDxqlkb9DmkOdId-3OG0D9V1jfL695EIxKg6SdfSAB7LKwH22kJzZ1XWcAvwh42D2KVOvJKre7yZ9_EKAW6...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "stepstone",
  "results": [
    {
      "company_name": "Sedo-Treepoint GmbH",
      "id": 14897701,
      "location": "Mengerskirchen",
      "platform": "stepstone",
      "posted_at": "2026-12-26T16:03:03+01:00",
      "title": "Softwareentwickler (m/w/d)",
      "url": "https://www.stepstone.de/stellenangebote--Softwareentwickler-m-w-d-Mengerskirchen-Sedo-Treepoint-GmbH--14897701-inline.html?rltr=1_1_25_seorl_m_0_0_0_0_1_0"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of job postings returned in the current response batch. |
| `next_page_token` | A string token used to request the next page of results, valid for 24 hours. |
| `pagination.has_more` | A boolean indicating whether additional pages of results remain available. |
| `pagination.page` | The current page number of the search results. |
| `results[].id` | The unique numerical identifier for the job posting on StepStone. |
| `results[].title` | The advertised job title for the listing. |
| `results[].company_name` | The name of the hiring organization. |
| `results[].location` | The primary city or region associated with the role. |
| `results[].posted_at` | The timestamp indicating when the job was listed. |
| `results[].url` | The direct web address to the full job description on StepStone. |

### Notes

- The limit parameter controls the number of results per request from 1 to 200, defaulting to 20.
- Pagination requires passing the exact next_page_token from the previous response while keeping all other parameters identical.
- Queries default to stepstone.de, and selecting another domain does not guarantee localized results outside Germany.
- Location values provide a soft search filter and do not strictly restrict output to the specified region.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stepstone/search.json`](../../../catalog/models/stepstone/search.json) · Store page: https://www.sandbase.ai/model/stepstone/search
