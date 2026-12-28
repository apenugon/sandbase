# JD.com Question Answers API: pricing, parameters and code examples

`jd/answers` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fanswers#inspect)

**Price:** $0.003666 per run in this example (actual price may vary) · **Modes:** sync

List all user and seller answers for a specific question on JD.com using its question ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003666 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003666)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fanswers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fanswers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/answers", "question_id": "101942965"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/answers', {'question_id': '101942965'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/answers", {
  "question_id": "101942965"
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
	result, err := c.Run(ctx, "jd/answers", sandbase.Params{
		"question_id": "101942965",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/answers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string |  | Optional. The JD.com product the question is on: the digit string or https://item.jd.com/<digits>.html without a query or fragment. When you pass it, only answers on that product come back, and a question on another…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 10 answers per page, each page billed as one call. A…  |
| `question_id` | string | yes | The ID of a JD.com question, the id of a questions row (digits only). answers returns every answer JD shows under it, the seller's included, up to 10 per page; question_answers returns only the seller answers. Any…  |

## Details

This API returns community and merchant answers posted under a designated JD.com question. It requires a question ID and optionally accepts an item ID to restrict answers to a single product. Results include answer text, author classification, engagement metrics, and timestamps.

### Use cases

- Analyze user sentiment and common feedback regarding specific product inquiries.
- Monitor official seller responses to customer questions on JD.com listings.
- Identify top consumer concerns by tracking the most upvoted answers.
- Aggregate consumer Q&A discussions to enrich competitor market research datasets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/answers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"question_id": "101942965"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `question_id` | string | Yes | The ID of a JD.com question, the id of a questions row (digits only). answers returns every answer JD shows under it, the seller's included, up to 10 per page; question_answers returns only the seller answers. Any other form returns 422. |
| `item_id` | string | No | Optional. The JD.com product the question is on: the digit string or https://item.jd.com/<digits>.html without a query or fragment. When you pass it, only answers on that product come back, and a question on another product returns an empty result that is not charged. A question with seller answers but no user answers returns them only if you pass it; otherwise it is not needed. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 10 answers per page, each page billed as one call. A page with fewer than 10 answers does not mean the end: only a missing next_page_token does. A token is valid for 24 hours, up to 100 pages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "answers",
  "count": 10,
  "next_page_token": "pt1.2lETBScaMCgV8uXMTaGwsTfDBTnjqS9CZ6l-HkeOM62IUCeb0sNXqMtu1ymEPmI1Dfix2mqvF42TKuSqLHGYgyQIYImuo6g5BkrmgfXugzuYDvUwIz1_UCekg4a_rZylGSVpK8k5a0exllighrGArkhmY...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "jd",
  "results": [
    {
      "author_name": "u***2",
      "id": "254832321",
      "is_buyer": true,
      "is_seller": false,
      "item_id": "100026667910",
      "like_count": 4,
      "platform": "jd",
      "position": 1,
      "posted_at": "2025-04-17T07:57:53+00:00",
      "question_id": "101942965",
      "text": "我买的卡的要死信号不好估计是翻新机"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of answer records returned in the current page. |
| `next_page_token` | Cursor token passed into subsequent requests to retrieve the next page. |
| `pagination.has_more` | Indicates whether additional pages of answers are available. |
| `results[].id` | Unique identifier of the answer. |
| `results[].author_name` | Masked username of the user who answered. |
| `results[].is_buyer` | Indicates whether the author verified having bought the product. |
| `results[].is_seller` | Indicates whether the answer was provided by the seller. |
| `results[].like_count` | Total number of likes received by the answer. |
| `results[].posted_at` | Timestamp showing when the answer was posted, in ISO 8601 format. |
| `results[].text` | Body text of the answer. |

### Notes

- The question_id parameter requires digits only; passing any other format returns a 422 error.
- Passing item_id filters answers exclusively to that product and ensures seller-only answers return if no buyer answers exist.
- Paginate by setting page_token to the previous response's next_page_token while keeping other parameters unchanged.
- A page containing fewer than 10 answers does not indicate the end of results; the listing ends only when next_page_token is omitted.

### Pricing

$0.003666 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/answers.json`](../../../catalog/models/jd/answers.json) · Store page: https://www.sandbase.ai/model/jd/answers
