# SEEK Company Reviews API: pricing, parameters and code examples

`seek/company-reviews` · data API · SEEK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/seek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=seek%2Fcompany-reviews#inspect)

**Price:** $0.013437 per run in this example (actual price may vary) · **Modes:** sync

List employee reviews, overall ratings, pros, and cons for an employer using its SEEK profile identifier or company URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.013437 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013437)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fcompany-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=seek%2Fcompany-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seek/company-reviews", "company_id": "432303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('seek/company-reviews', {'company_id': '432303'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("seek/company-reviews", {
  "company_id": "432303"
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
	result, err := c.Run(ctx, "seek/company-reviews", sandbase.Params{
		"company_id": "432303",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/seek/company-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_id` | string | yes | The company's numeric profile ID, the company_id from job_detail, or a company page link such as https://www.seek.com.au/companies/anz-432303.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns employee feedback for an employer, including individual scores, reviewer job titles, locations, pros, and cons. It also provides the employer's overall rating and total review count across all submissions. Requests require a numeric company ID, an ID from job details, or a SEEK company page link.

### Use cases

- Evaluating employer reputation and workplace sentiment across specific job functions.
- Comparing employee satisfaction ratings and common complaints across competing firms.
- Tracking changes in employee sentiment and feedback over time.
- Aggregating pros and cons data to audit workplace culture strengths and weaknesses.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/seek/company-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "432303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | Yes | The company's numeric profile ID, the company_id from job_detail, or a company page link such as https://www.seek.com.au/companies/anz-432303. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "company_reviews",
  "count": 10,
  "next_page_token": "pt1.jH8zbxJsTaXmPMGQcSiC2JGF_mn8BM0iAx3aUxKqERCANH3nQCL4qGA20hjwjn3BSwgnqjk82IXp2JetR6LCCmWXYQ3ofpujMnhv_kYDZ9ijYW6NusQrwiIO5Y4V33dkOpDEvTnMwho6ZptoSR-7dNDUX...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "seek",
  "results": [
    {
      "company_id": "432303",
      "company_name": "ANZ",
      "company_rating": 3.3,
      "cons": "Everything went downhill the moment we were sold to ANZ. It was hard to get necessary supplies to run a branch, HR cannot be contacted & when you managed to ...",
      "id": "178528543531664",
      "job_title": "Personal Banker",
      "location": "Sydney NSW 2000",
      "platform": "seek",
      "posted_at": "2026-07-29T00:37:15+00:00",
      "pros": "It was great when Suncorp Bank was still under the Suncorp Group. Great work life balance, good rewards for those who do the right thing and the Group was ve...",
      "rating": 1,
      "rating_scale": 5,
      "total_count": 701
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].company_name` | Name of the reviewed employer. |
| `results[].company_rating` | Overall average score for the employer across all submitted reviews. |
| `results[].total_count` | Total count of reviews recorded for the employer. |
| `results[].rating` | Score assigned by the employee for this specific review. |
| `results[].job_title` | Role or position held by the reviewer. |
| `results[].pros` | Positive workplace aspects shared by the employee. |
| `results[].cons` | Negative workplace aspects shared by the employee. |
| `results[].posted_at` | Timestamp indicating when the review was submitted. |
| `next_page_token` | Token passed to retrieve the subsequent page of results. |

### Notes

- The company_id parameter accepts a numeric company ID, an ID from job details, or a full SEEK company URL.
- Each response yields up to 10 reviews per call, with a cap of 50 pages total.
- To retrieve subsequent results, pass next_page_token into page_token while keeping other parameters identical.

### Pricing

$0.013437 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/seek/company-reviews.json`](../../../catalog/models/seek/company-reviews.json) · Store page: https://www.sandbase.ai/model/seek/company-reviews
