# JD.com Product Questions and Answers API: pricing, parameters and code examples

`jd/questions` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fquestions#inspect)

**Price:** $0.003666 per run in this example (actual price may vary) · **Modes:** sync

Get user-submitted questions and community or seller answers for a specific JD.com product using its item ID. Retrieve question details, reply texts, author names, and timestamps across paginated results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003666 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003666)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fquestions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fquestions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/questions", "item_id": "100270865468"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/questions', {'item_id': '100270865468'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/questions", {
  "item_id": "100270865468"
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
	result, err := c.Run(ctx, "jd/questions", sandbase.Params{
		"item_id": "100270865468",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string | yes | The JD.com product whose Q&A you want: the digit string or https://item.jd.com/<digits>.html without a query or fragment. A product that does not exist returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Usually 10 questions per page; each page is one call.…  |

## Details

This endpoint returns question-and-answer threads associated with a specified JD.com listing. It requires a valid product item identifier and supports cursor-based pagination via page tokens. Each result includes question text, answer counts, author information, and individual response entries.

### Use cases

- Monitor consumer concerns and common inquiries regarding a specific catalog item.
- Track official merchant replies to verify customer support coverage on product listings.
- Audit platform Q&A sections for recurring quality or authenticity complaints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "100270865468"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | The JD.com product whose Q&A you want: the digit string or https://item.jd.com/<digits>.html without a query or fragment. A product that does not exist returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Usually 10 questions per page; each page is one call. Neighboring pages can repeat a question, so drop duplicates by id. Tokens last 24 hours, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "questions",
  "count": 10,
  "next_page_token": "pt1.-jTK1G9FhawfGhRqOIZUFMwDaBj1i0Mwhwzj3a1GmP5SyMiJjeHDPivS34MF_hsOhkzK_TodNq-WMoIHcoMZK78_1MILoPgsFLc_b-KJ8i3jBNd_e4pUPxTDRFu9_IRw7mQ6dvc_wJilX9k8Zl7otmikg...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "jd",
  "results": [
    {
      "answer_count": 2,
      "answers": [
        {
          "author_name": "Apple产品京东自营旗舰店",
          "id": "425063168",
          "ip_location": "四川",
          "like_count": 1,
          "posted_date": "2026-11-22",
          "text": "您好！AirPods Pro（第三代）的音质重点在于 Apple 定制高振幅驱动单元、高动态范围放大器、自适应均衡、支持动态头部追踪的个性化空间音频，以及自适应音频、通透模式、对话感知、语音突显、个性化音量、降低高音量等功能，整体呈现更均衡、沉浸、清晰且动态表现更丰富的聆听体验。如果您还有的别的疑问，欢迎您随时进..."
        }
      ],
      "author_name": "b***0",
      "has_more_answers": false,
      "id": "167310593",
      "ip_location": "广东",
      "item_id": "100270865468",
      "platform": "jd",
      "position": 1,
      "posted_date": "2026-11-21",
      "question_count": 822,
      "seller_answer_count": 1,
      "text": "音质与Sony对比"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of question items returned in the current page. |
| `next_page_token` | The cursor string to pass into the next request to fetch the following page of results. |
| `pagination.has_more` | Indicates whether additional pages of questions remain available. |
| `results[].id` | The unique identifier for the specific product question. |
| `results[].text` | The text content of the posted question. |
| `results[].question_count` | The total number of questions listed for this product. |
| `results[].seller_answer_count` | The number of answers provided directly by the seller. |
| `results[].answers[].id` | The unique identifier of an individual answer. |
| `results[].answers[].author_name` | The display name of the user or store profile that provided the answer. |
| `results[].answers[].text` | The text content of the reply. |

### Notes

- The item_id parameter accepts either a raw numeric string or a standard URL in the format https://item.jd.com/<digits>.html.
- Omit page_token on the initial request, then pass the returned next_page_token value for successive pages without altering other parameters.
- Page tokens remain valid for 24 hours, and requests for nonexistent products return empty result lists.
- Consecutive pages can occasionally repeat questions, requiring deduplication by question id.

### Pricing

$0.003666 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/questions.json`](../../../catalog/models/jd/questions.json) · Store page: https://www.sandbase.ai/model/jd/questions
