# Quora Question Search API: pricing, parameters and code examples

`quora/questions` · data API · Quora · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/quora.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=quora%2Fquestions#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search for Quora questions matching specific keywords and retrieve engagement metrics like answer counts and follower numbers. It takes a search query and optional pagination parameters.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fquestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fquestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/questions", "keyword": "programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('quora/questions', {'keyword': 'programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("quora/questions", {
  "keyword": "programming"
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
	result, err := c.Run(ctx, "quora/questions", sandbase.Params{
		"keyword": "programming",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/quora/questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL.  |
| `date_range` | string |  | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns a list of Quora questions related to a specified keyword. Each record includes the question title, URL, answer count, comment count, and follower count. Provide a search keyword and use page tokens to navigate through subsequent pages of results.

### Use cases

- Monitor community questions regarding specific programming languages or software tools.
- Identify trending queries and topics that have high follower and answer engagement.
- Gather user questions to build common FAQs for product documentation.
- Analyze public sentiment and common pain points around a specific industry topic.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/quora/questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "programming"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL. |
| `date_range` | string | No | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and past_year_last_12_months. Right now windows shorter than a year, and any window on questions, can't be fetched: the call returns an error at once and isn't charged, so call again without it. Setting this parameter overrides any legacy time_filter values. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "questions",
  "count": 20,
  "next_page_token": "pt1.wm1sQZ5EoDxISaM4Qn8vBIkaL6DWd4f6KwQ6WT463EpE504bja6SQTO7A93rox1lLYb4VzAV4bv9Um__kFFNrnId6t79jaiY_eQSNOOeT2M8pLXe1psolsrVaiBqhysgHhTAYx1e5PNoIL7h3VfKQTU31...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "quora",
  "results": [
    {
      "answer_count": 13,
      "comment_count": 0,
      "follower_count": 1,
      "platform": "quora",
      "title": "What is programming? What are some examples?",
      "type": "question",
      "url": "https://www.quora.com/What-is-programming-What-are-some-examples"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of results returned in the current response. |
| `next_page_token` | Token passed to subsequent requests to fetch the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `pagination.page` | The current page number in the result set. |
| `results[].title` | The text of the Quora question. |
| `results[].url` | The direct URL to the question on Quora. |
| `results[].answer_count` | The total number of answers submitted for the question. |
| `results[].comment_count` | The total number of comments left on the question. |
| `results[].follower_count` | The number of users following the question for updates. |

### Notes

- Omit the page_token on the initial request, then pass the exact next_page_token value to retrieve further pages.
- The date_range filter is currently unsupported for questions and will return an immediate error if supplied.
- The limit parameter accepts integer values from 1 to 200, defaulting to 20.
- A next_page_token remains valid for 24 hours and will be absent on the final page of results.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/quora/questions.json`](../../../catalog/models/quora/questions.json) · Store page: https://www.sandbase.ai/model/quora/questions
