# Glassdoor Company Interviews API: pricing, parameters and code examples

`glassdoor/interviews` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/glassdoor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=glassdoor%2Finterviews#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List candidate interview experiences, questions, and hiring outcomes for an employer using a Glassdoor company URL. Filter interview records by start date and paginate through historical submissions.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Finterviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=glassdoor%2Finterviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/interviews", "url": "https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/interviews', {'url': 'https://www.glassdoor.com/Overview/Working-at-Google-EI_IE9079.11,17.htm'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("glassdoor/interviews", {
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
	result, err := c.Run(ctx, "glassdoor/interviews", sandbase.Params{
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

Same call via the path form: `POST /v1/api/glassdoor/interviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A full Glassdoor company Overview or Reviews URL that preserves the company slug and its E or IE numeric identifier. The profile, reviews, salaries, interviews, and jobs actions are scoped to that company; a single job…  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `since` | string |  | The lower date boundary in YYYY-MM-DD format: the review start date for reviews and the interview start date for interviews. It takes precedence over start_date and does not apply to profile, salaries, or jobs.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns interview reviews, assessment questions, difficulty scores, and offer outcomes for a specified employer. It requires a Glassdoor company Overview or Reviews URL containing the numeric company identifier. Optional parameters control the page size, page tokens, and lower date boundaries.

### Use cases

- Analyze common interview questions asked for specific job roles at target employers.
- Track interview difficulty ratings and offer outcomes across different company departments.
- Measure the duration of hiring processes from initial application to final decision.
- Assess candidate recruitment sentiment and channel sources across industry competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/interviews" \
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
| `since` | string | No | The lower date boundary in YYYY-MM-DD format: the review start date for reviews and the interview start date for interviews. It takes precedence over start_date and does not apply to profile, salaries, or jobs. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "interviews",
  "count": 20,
  "next_page_token": "pt1.c-FG5CL6wf4UuaN5J0xpb4e3ssQ4bTpP1vKSdCyVmUzomILDB4fG_fUBifsc0JAAAvvWZxiArRgDmJ4WUFGdYlE50F0Yplh4TmaOWY7rpeIoXYTHMqEbifbTqHCPUtMMA3yzUODSTIs9YnZI_mKXJz9o1...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "glassdoor",
  "results": [
    {
      "company_name": "Google",
      "difficulty": "AVERAGE",
      "experience": "POSITIVE",
      "helpful_count": 0,
      "id": 106701757,
      "job_title": "Apprentice",
      "location": "India",
      "outcome": "ACCEPT_OFFER",
      "platform": "glassdoor",
      "posted_at": "2026-11-01T00:00:00+00:00",
      "process_description": "The interview process was smooth and well-structured. It included technical discussions, problem-solving scenarios, and questions around my understanding of ...",
      "questions": [
        "The main focus was on SQL concepts, particularly writing queries, understanding joins, subqueries, and explaining the logic behind my approach. They also exp..."
      ],
      "source": "APPLIED_ONLINE"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].job_title` | Job title associated with the interview process. |
| `results[].difficulty` | Candidate rating of the interview difficulty level. |
| `results[].experience` | Overall sentiment reported for the interview experience. |
| `results[].outcome` | Final result of the hiring process, such as receiving or accepting an offer. |
| `results[].process_description` | Candidate narrative detailing interview stages, timeline, and structure. |
| `results[].questions[]` | Specific technical, situational, or behavioral questions asked during the interview. |
| `results[].duration_days` | Total number of days elapsed during the interview process. |
| `results[].source` | Application method used by the candidate, such as an online application or referral. |
| `next_page_token` | Pagination cursor token used to request the next set of interview records. |

### Notes

- The url parameter must point to a company Overview or Reviews page preserving the numeric company identifier; individual job URLs are not accepted.
- Filter records by interview date by supplying the since parameter in YYYY-MM-DD format.
- Pagination tokens are valid for 24 hours and should be passed to page_token without modifying other parameters.
- Certain optional fields, including duration_days, source, and negotiation details, are omitted if not submitted by the reviewer.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/interviews.json`](../../../catalog/models/glassdoor/interviews.json) · Store page: https://www.sandbase.ai/model/glassdoor/interviews
