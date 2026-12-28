# Glassdoor Company Salaries API: pricing, parameters and code examples

`glassdoor/salaries` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/glassdoor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=glassdoor%2Fsalaries#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List role-based compensation statistics and salary ranges for an organization using its Glassdoor profile URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Fsalaries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Fsalaries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/salaries", "url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/salaries', {'url': 'https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("glassdoor/salaries", {
  "url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"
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
	result, err := c.Run(ctx, "glassdoor/salaries", sandbase.Params{
		"url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/glassdoor/salaries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A full Glassdoor company Overview or Reviews URL that preserves the company slug and its E or IE numeric identifier. The profile, reviews, salaries, interviews, and jobs actions are scoped to that company; a single job…  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns compensation distributions, job titles, and submission counts for a specific organization. It requires a Glassdoor company Overview or Reviews URL that includes the E or IE numeric identifier. Responses provide median and percentile values for base and total compensation across distinct roles.

### Use cases

- Benchmark internal compensation bands against competitor salary metrics.
- Evaluate role-based remuneration across seniority levels within a target organization.
- Support candidate recruiting negotiations with aggregate salary data.
- Analyze industry compensation trends across specific professional titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/salaries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A full Glassdoor company Overview or Reviews URL that preserves the company slug and its E or IE numeric identifier. The profile, reviews, salaries, interviews, and jobs actions are scoped to that company; a single job URL is not a company identifier. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "salaries",
  "count": 20,
  "next_page_token": "pt1.avNcx2-rsn-79-7ZqKeDF4lrEg-K8fO9lrKNRd0U8pWQArOrMsE-otUQDwbNjcGAvgl6002hATiDLiv5C3LNp3Sa57RwNOQlAa06JT3tZAtBy3yy9zAsU5tdEdXw9XXeM8Oeeoe8X6Ry9496IWQWdVQUK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "glassdoor",
  "results": [
    {
      "base_pay_median": 176776.22,
      "base_pay_p10": 144297.03,
      "base_pay_p90": 216566.01,
      "currency": "USD",
      "job_title": "Software Engineer",
      "pay_period": "ANNUAL",
      "platform": "glassdoor",
      "salary_count": 51685,
      "total_pay_median": 287724.28
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of job salary summaries returned in the current response page. |
| `next_page_token` | Token used to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional salary records are available. |
| `results[].job_title` | Job title associated with the compensation statistics. |
| `results[].currency` | Currency code for the reported compensation amounts. |
| `results[].pay_period` | Time interval for the reported earnings figures, such as ANNUAL. |
| `results[].salary_count` | Number of individual salary submissions used to calculate the statistics. |
| `results[].base_pay_median` | Median base compensation for the position. |
| `results[].base_pay_p10` | Tenth percentile value of base compensation for the position. |
| `results[].total_pay_median` | Median total compensation for the position, including incentives and bonuses. |

### Notes

- The url parameter must be a full company Overview or Reviews link containing an E or IE numeric identifier rather than a single job post URL.
- Pagination requires passing the exact next_page_token from the previous response into page_token with all other parameters unchanged.
- Tokens remain valid for 24 hours and are omitted on the final page of results.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/salaries.json`](../../../catalog/models/glassdoor/salaries.json) · Store page: https://www.sandbase.ai/model/glassdoor/salaries
