# Wildberries Product Questions API: pricing, parameters and code examples

`wildberries/questions` · data API · Wildberries · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wildberries.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wildberries%2Fquestions#inspect)

**Price:** $0.007249 per run in this example (actual price may vary) · **Modes:** sync

List customer questions and seller answers for a specific Wildberries item using its product ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.007249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Fquestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wildberries%2Fquestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wildberries/questions", "product_id": "146972802"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wildberries/questions', {'product_id': '146972802'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wildberries/questions", {
  "product_id": "146972802"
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
	result, err := c.Run(ctx, "wildberries/questions", sandbase.Params{
		"product_id": "146972802",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wildberries/questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |
| `product_id` | string | yes | Product number, such as 146972802, or the product's wildberries.ru link.  |

## Details

Retrieve buyer questions and corresponding seller replies for a single Wildberries listing. Supply a product ID number or a direct Wildberries product page URL. Responses return up to 20 records per call, with support for pagination to access older questions.

### Use cases

- Analyze recurring customer inquiries to identify missing product specifications on listing descriptions.
- Monitor seller response times and support quality across competing merchandise.
- Identify common product sizing or compatibility concerns raised by shoppers.
- Track restock queries to estimate unmet consumer demand for out-of-stock items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wildberries/questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "146972802"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Product number, such as 146972802, or the product's wildberries.ru link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "questions",
  "count": 20,
  "next_page_token": "pt1.qDwCkHIgtssJWlJZO_H5IgOkfHbLPhwBZq2JOG48bbxE0truk0kNLBih_ngSV1OqfLe_Ox6scLqhwYjmvMziZRLqmh2ogcY8IBVAjWNtwWSLY4jramA-N_WnTYu1hDGwhcnzEkwwOk-ut2swSRG8g8wCA...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "wildberries",
  "results": [
    {
      "answer_text": "Добрый день, данной модели больше не будет.",
      "answered_at": "2025-08-13T14:15:38.531381+00:00",
      "author_name": "Наталья",
      "platform": "wildberries",
      "posted_at": "2025-07-13T14:49:57.760029+00:00",
      "product_id": "67508839",
      "question_id": "UqRDBJgB9r9Nr8y2oT8e",
      "text": "сколько вы ещё будете обещать поставку данной модели?",
      "total_count": 771
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of question records included in the current page. |
| `next_page_token` | Token to pass in the subsequent request to fetch the next page of results. |
| `pagination.has_more` | Flag indicating whether more pages of questions are available. |
| `pagination.page` | Sequential index of the current results page. |
| `results[].question_id` | Unique alphanumeric identifier for the question. |
| `results[].text` | Text content of the question asked by the customer. |
| `results[].author_name` | Name of the customer who posted the question. |
| `results[].posted_at` | Timestamp when the question was originally submitted. |
| `results[].answer_text` | Text of the seller's reply to the question. |
| `results[].answered_at` | Timestamp when the seller replied to the question. |

### Notes

- Provide either a numeric product ID or a full wildberries.ru product URL in the request.
- Each page delivers 20 items, with a maximum depth of 500 questions per listing.
- Leave page_token empty for the initial request, then pass next_page_token exactly as received for successive requests.

### Pricing

$0.007249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wildberries/questions.json`](../../../catalog/models/wildberries/questions.json) · Store page: https://www.sandbase.ai/model/wildberries/questions
