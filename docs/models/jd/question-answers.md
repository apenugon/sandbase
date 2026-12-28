# JD.com Product Question Answers API: pricing, parameters and code examples

`jd/question-answers` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fquestion-answers#inspect)

**Price:** $0.003666 per run in this example (actual price may vary) · **Modes:** sync

Get seller answers submitted for a specific question on a JD.com product using the item ID and question ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003666 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003666)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fquestion-answers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fquestion-answers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/question-answers", "item_id": "100270865468", "question_id": "166721745"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/question-answers', {'item_id': '100270865468', 'question_id': '166721745'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/question-answers", {
  "item_id": "100270865468",
  "question_id": "166721745"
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
	result, err := c.Run(ctx, "jd/question-answers", sandbase.Params{
		"item_id": "100270865468",
		"question_id": "166721745",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/question-answers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `item_id` | string | yes | The JD.com product the question is on, the same item_id you passed to questions: the digit string or https://item.jd.com/<digits>.html without a query or fragment.  |
| `question_id` | string | yes | The ID of a JD.com question, the id of a questions row (digits only). question_answers returns every seller answer JD shows under it in one call, with no paging; pass the item_id of the product the question is on. A…  |

## Details

Retrieve all seller answers posted under a specific question on a JD.com item. Provide the product item ID and the question ID to inspect answer text, author roles, and response dates. All available answers for the target question return in a single response.

### Use cases

- Analyze official vendor replies to pre-sale customer inquiries.
- Monitor delivery, activation, and warranty guidelines shared directly by merchants.
- Extract customer support responses for competitor catalog research.
- Track seller engagement and feedback quality across product categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/question-answers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "100270865468", "question_id": "166721745"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | The JD.com product the question is on, the same item_id you passed to questions: the digit string or https://item.jd.com/<digits>.html without a query or fragment. |
| `question_id` | string | Yes | The ID of a JD.com question, the id of a questions row (digits only). question_answers returns every seller answer JD shows under it in one call, with no paging; pass the item_id of the product the question is on. A question whose seller_answer_count is 0 returns an empty result; any other form returns 422. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "question_answers",
  "count": 1,
  "platform": "jd",
  "results": [
    {
      "author_name": "供应商回答",
      "author_type": 5,
      "id": "424284205",
      "item_id": "100270865468",
      "like_count": 0,
      "platform": "jd",
      "posted_date": "2026-11-10",
      "question_id": "166721745",
      "text": "您好！尊敬的客户，国补订单上门拍照激活说明：签收时需开箱或开机拍照；京东物流小哥将为您送货上门，并协助您完成盒身SN拍照验收。如您未予以配合，订单将被取消并退还您款项。感谢您对店铺的关注和支持！"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of answers returned in the response. |
| `results[].id` | The unique identifier of the answer. |
| `results[].author_name` | The display label or title of the respondent, such as supplier or seller. |
| `results[].author_type` | Numeric code indicating the account role or authorization level of the respondent. |
| `results[].text` | The full text content of the answer. |
| `results[].posted_date` | The date when the answer was posted, formatted as YYYY-MM-DD. |
| `results[].like_count` | The number of helpful votes or likes the answer received. |
| `results[].item_id` | The product identifier matching the target question. |
| `results[].question_id` | The identifier of the question this entry answers. |

### Notes

- item_id accepts either a digit string or a standard URL in the format https://item.jd.com/<digits>.html without query parameters.
- question_id must be provided as digits only.
- The call delivers all seller answers at once with no pagination.
- Questions with zero seller answers return an empty results list.

### Pricing

$0.003666 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/question-answers.json`](../../../catalog/models/jd/question-answers.json) · Store page: https://www.sandbase.ai/model/jd/question-answers
