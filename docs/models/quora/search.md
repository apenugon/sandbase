# Quora Keyword Search API: pricing, parameters and code examples

`quora/search` · data API · Quora · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/quora.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=quora%2Fsearch#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Quora for questions, answers, posts, profiles, and spaces matching a target keyword. Retrieve engagement metrics, text snippets, author details, and direct links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/search", "keyword": "how to learn Python"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('quora/search', {'keyword': 'how to learn Python'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("quora/search", {
  "keyword": "how to learn Python"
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
	result, err := c.Run(ctx, "quora/search", sandbase.Params{
		"keyword": "how to learn Python",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/quora/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL.  |
| `date_range` | string |  | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `content_type` | string |  | Explicitly overrides default result entity types for Quora actions. Allowed values are all_types_mixed_results, question_question_pages, answer_answer_records, post_space_posts, profile_user_profiles,…  |

## Details

This endpoint returns Quora content matching a designated keyword search term across multiple entity formats. It requires a keyword and accepts optional parameters to filter by entity type, date ranges, and page size. Output includes engagement counters, author profiles, and question contexts.

### Use cases

- Track brand or product mentions across community discussions and answers.
- Identify common user questions to guide educational material and product documentation.
- Locate subject-matter experts and active contributors within specific industry topics.
- Gather public opinion and sentiment surrounding emerging technical trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/quora/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "how to learn Python"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL. |
| `content_type` | string | No | Explicitly overrides default result entity types for Quora actions. Allowed values are all_types_mixed_results, question_question_pages, answer_answer_records, post_space_posts, profile_user_profiles, topic_topic_pages, and space_quora_spaces. Omit this parameter to retain specialized action semantics like questions. |
| `date_range` | string | No | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and past_year_last_12_months. Right now windows shorter than a year, and any window on questions, can't be fetched: the call returns an error at once and isn't charged, so call again without it. Setting this parameter overrides any legacy time_filter values. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.TO3fiEQnPj06je4BFZx5cZX_SS7b-w1Y_3IN7sLSkkvMPFjfakcTR7A1KAWJehQAjbxnuYGs38ARA7BIcLdCKyv59YhKwgUp4aufaMip9wF8LhrZroMurU8Z1WEQMaHdv3GelkRlCpPlvCy8GHh_o_Dgj...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "quora",
  "results": [
    {
      "answer_count": 54,
      "comment_count": 0,
      "follower_count": 4,
      "platform": "quora",
      "title": "As a beginner, how should I start learning Python? What should I learn in that and how?",
      "type": "question",
      "url": "https://www.quora.com/As-a-beginner-how-should-I-start-learning-Python-What-should-I-learn-in-that-and-how"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token used to fetch the subsequent page of search results. |
| `results[].type` | The entity classification of the item, such as question or answer. |
| `results[].title` | The headline or question text of the matched entity. |
| `results[].url` | The direct web address of the Quora item. |
| `results[].author_name` | The name of the user who contributed the content. |
| `results[].upvote_count` | The total number of upvotes registered on an answer. |
| `results[].view_count` | The total number of times the content has been viewed. |
| `results[].answer_count` | The total number of answers submitted for a question thread. |

### Notes

- Provide `next_page_token` from the previous response to paginate through results; tokens remain valid for 24 hours.
- Setting a `date_range` shorter than one year or applying date filters to question searches returns an error.
- The `limit` parameter accepts integers from 1 to 200, defaulting to 20 items per request.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/quora/search.json`](../../../catalog/models/quora/search.json) · Store page: https://www.sandbase.ai/model/quora/search
