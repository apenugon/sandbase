# Quora Answer Search API: pricing, parameters and code examples

`quora/answers` · data API · Quora · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/quora.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=quora%2Fanswers#inspect)

**Price:** $0.002084–$0.02084 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Quora answers matching specific keywords. Returns answer text, author profiles, question links, and engagement counts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=200 | 0.02084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fanswers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=quora%2Fanswers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quora/answers", "keyword": "programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('quora/answers', {'keyword': 'programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("quora/answers", {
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
	result, err := c.Run(ctx, "quora/answers", sandbase.Params{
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

Same call via the path form: `POST /v1/api/quora/answers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `keyword` | string | yes | Specifies search keywords across Quora search actions including questions, answers, posts, profiles, and topics. It performs keyword search across those entity types and does not fetch single objects by direct URL.  |
| `date_range` | string |  | Filters results by publishing window across Quora actions. Supported values are all_time_broadest_discovery, past_hour_very_recent_results, past_day_last_24_hours, past_week_last_7_days, past_month_last_30_days, and…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

Search for user answers across Quora using keyword queries. Each result provides the answer text, author credentials, upvote and view counts, and references to the parent question. Requests require a search keyword and accept optional page limits and date filters.

### Use cases

- Analyze community opinions and detailed feedback on specific industry topics.
- Track engagement metrics like views and upvotes for top answers across target subjects.
- Collect expert credentials and author profiles contributing to specialized fields.
- Aggregate common explanations and technical tutorials shared for software tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/quora/answers" \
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
  "action": "answers",
  "count": 20,
  "next_page_token": "pt1.8X7wM-7kXEzHbdeOF6H87ORT9vin-ENF9dCmSHrP17PTAHz1rNkE9XgMT1GrDSDVr_nID0box0ZYY-uEAeEgVGpSHr7ykWlur2gvaWO-MweO0qxWjqCGDgFYo9lD0lFyO8FiqFvW5Jru96feyQ69_IRh_...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "quora",
  "results": [
    {
      "author_credential": "Data Scientist (2019-present)",
      "author_name": "Ajay Halthor",
      "author_url": "https://www.quora.com/profile/Ajay-Halthor",
      "comment_count": 5,
      "platform": "quora",
      "posted_at": "2016-07-23T17:43:24.916000+00:00",
      "question_id": "1008380",
      "question_url": "https://www.quora.com/What-is-coding",
      "share_count": 0,
      "text": "Though coding and programming are sometimes used interchangeably, there actually is a giant disparity between the two!\nProgramming is more along the lines of...",
      "title": "What is coding?",
      "type": "answer",
      "upvote_count": 34,
      "url": "https://www.quora.com/What-is-coding/answer/Ajay-Halthor",
      "view_count": 6141
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | The title of the question associated with the answer. |
| `results[].text` | The text body of the answer. |
| `results[].author_name` | The full name of the user who provided the answer. |
| `results[].author_credential` | The professional role or background snippet listed on the author's profile. |
| `results[].posted_at` | The timestamp indicating when the answer appeared on the site. |
| `results[].upvote_count` | The total number of upvotes the answer received. |
| `results[].view_count` | The total number of views recorded on the answer. |
| `results[].url` | The direct web address of the answer. |
| `next_page_token` | The token string passed into subsequent requests to fetch the next page of results. |

### Notes

- Pass the next_page_token value into subsequent calls with unchanged parameters to paginate through result lists.
- The limit parameter accepts integer values from 1 to 200, defaulting to 20.
- Date filter windows shorter than one year cause errors and must be omitted or broadened.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/quora/answers.json`](../../../catalog/models/quora/answers.json) · Store page: https://www.sandbase.ai/model/quora/answers
