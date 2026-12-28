# Zhihu User Questions API: pricing, parameters and code examples

`zhihu/user-questions` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhihu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Fuser-questions#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List questions asked by a specific Zhihu user using their profile URL or profile ID. Returns question titles, identifiers, answer counts, follower counts, and timestamps.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fuser-questions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fuser-questions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/user-questions", "url": "jackfrued"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/user-questions', {'url': 'jackfrued'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/user-questions", {
  "url": "jackfrued"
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
	result, err := c.Run(ctx, "zhihu/user-questions", sandbase.Params{
		"url": "jackfrued",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhihu/user-questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhihu user: a profile link (https://www.zhihu.com/people/<profile ID>, or /org/<profile ID> for an organisation account) or the profile ID alone, such as jackfrued. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 rows per page (the last page may hold fewer); two…  |

## Details

This endpoint retrieves the questions asked by a given Zhihu personal or organization account. It takes a profile URL or user ID and returns questions ordered from newest to oldest along with engagement metrics. Detailed question metadata like topics, view counts, and full descriptions are omitted here and can be retrieved using the question identifier.

### Use cases

- Track inquiry topics and research interests of subject-matter experts over time.
- Audit user activity and submission history for community moderation.
- Analyze questions posted by corporate accounts for competitive market intelligence.
- Collect question identifiers to retrieve detailed discussion threads and answers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/user-questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "jackfrued"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhihu user: a profile link (https://www.zhihu.com/people/<profile ID>, or /org/<profile ID> for an organisation account) or the profile ID alone, such as jackfrued. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 rows per page (the last page may hold fewer); two neighbouring pages occasionally repeat a row, so deduplicate by id. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_questions",
  "count": 3,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "zhihu",
  "results": [
    {
      "answer_count": 12,
      "author_id": "2cbf18f7e62649d8cedbd6a86a773441",
      "author_name": "Python-Jack",
      "author_url": "https://www.zhihu.com/people/jackfrued",
      "author_url_token": "jackfrued",
      "follower_count": 13,
      "id": "387654087",
      "platform": "zhihu",
      "posted_at": "2020-04-14T03:51:11+00:00",
      "question_type": "normal",
      "title": "公司应该如何处理能力特别出众但是不按公司套路出牌的员工？",
      "type": "question",
      "updated_at": "2020-04-15T04:48:24+00:00",
      "url": "https://www.zhihu.com/question/387654087"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of question items returned in the current response. |
| `next_page_token` | Token used to retrieve the next page of results, or null if no further pages exist. |
| `results[].id` | Unique numerical identifier for the question. |
| `results[].title` | Title of the question. |
| `results[].url` | Direct URL to the question on Zhihu. |
| `results[].answer_count` | Total number of answers provided to the question. |
| `results[].follower_count` | Number of users following the question. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the question was first posted. |
| `results[].author_name` | Display name of the user who asked the question. |

### Notes

- Accepts a full Zhihu user profile URL, an organization profile URL, or just the profile ID string.
- Each page yields up to 20 questions; pass the received next_page_token into page_token to fetch subsequent records.
- Adjacent pages occasionally return overlapping questions, so deduplicate items by their id field.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhihu/user-questions.json`](../../../catalog/models/zhihu/user-questions.json) · Store page: https://www.sandbase.ai/model/zhihu/user-questions
