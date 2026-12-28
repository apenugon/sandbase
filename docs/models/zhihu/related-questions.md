# Zhihu Related Questions API: pricing, parameters and code examples

`zhihu/related-questions` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhihu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Frelated-questions#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List up to five related questions for a given Zhihu question URL or numeric identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Frelated-questions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Frelated-questions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/related-questions", "url": "https://www.zhihu.com/question/265808959"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/related-questions', {'url': 'https://www.zhihu.com/question/265808959'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/related-questions", {
  "url": "https://www.zhihu.com/question/265808959"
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
	result, err := c.Run(ctx, "zhihu/related-questions", sandbase.Params{
		"url": "https://www.zhihu.com/question/265808959",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhihu/related-questions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhihu question link (https://www.zhihu.com/question/<question ID>), an answer link under it, or the numeric question ID. Up to 5 related questions come back, without paging. A link that is not a question returns 422.  |

## Details

Retrieve related questions recommended by Zhihu for a specific discussion. The endpoint takes a full question URL, an answer link under that question, or a numeric question ID. It outputs question details including answer totals, follower counts, and direct links.

### Use cases

- Discovering alternative community queries on a given topic.
- Mapping thematic clusters across related user inquiries.
- Identifying active discussions linked to a central question.
- Building recommendation links between relevant discussion threads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/related-questions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.zhihu.com/question/265808959"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhihu question link (https://www.zhihu.com/question/<question ID>), an answer link under it, or the numeric question ID. Up to 5 related questions come back, without paging. A link that is not a question returns 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_questions",
  "count": 4,
  "platform": "zhihu",
  "results": [
    {
      "answer_count": 3,
      "comment_count": 0,
      "follower_count": 4,
      "id": "586851444",
      "platform": "zhihu",
      "posted_at": "2023-02-28T23:21:43+00:00",
      "title": "怎样学习 python 爬虫最有效果？",
      "type": "question",
      "updated_at": "2023-02-28T23:21:43+00:00",
      "url": "https://www.zhihu.com/question/586851444"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of related questions returned in the results. |
| `results[].id` | The numeric identifier of the related question. |
| `results[].title` | The title text of the related question. |
| `results[].url` | The direct web address of the related question. |
| `results[].answer_count` | The number of answers submitted for the question. |
| `results[].comment_count` | The number of comments attached to the question. |
| `results[].follower_count` | The number of members following the question. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the question appeared. |

### Notes

- Accepts a full Zhihu question URL, a specific answer URL under that question, or the numeric question ID.
- Returns up to 5 related questions without pagination parameters.
- Passing an invalid or non-question URL results in an HTTP 422 status.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhihu/related-questions.json`](../../../catalog/models/zhihu/related-questions.json) · Store page: https://www.sandbase.ai/model/zhihu/related-questions
