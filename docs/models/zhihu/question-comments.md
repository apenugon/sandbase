# Zhihu Question Comments API: pricing, parameters and code examples

`zhihu/question-comments` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhihu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Fquestion-comments#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List top-level comments posted on a Zhihu question using a question URL, answer URL, or numeric question ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fquestion-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fquestion-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/question-comments", "url": "https://www.zhihu.com/question/265808959"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/question-comments', {'url': 'https://www.zhihu.com/question/265808959'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/question-comments", {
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
	result, err := c.Run(ctx, "zhihu/question-comments", sandbase.Params{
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

Same call via the path form: `POST /v1/api/zhihu/question-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhihu question link (https://www.zhihu.com/question/<question ID>), an answer link under it, or the numeric question ID. The comments returned are on the question itself, not on its answers.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same url. 10 top-level comments per page in Zhihu's default order, each page is one…  |

## Details

Retrieve comments posted directly on a Zhihu question rather than on its individual answers. Supply a question link, an answer link, or a numeric question ID to view discussion entries. Responses include author details, reaction counts, and timestamps with pagination support.

### Use cases

- Extract community feedback and reactions posted directly on a question prompt.
- Track sentiment and user perspectives on trending Zhihu discussions.
- Identify top-liked comments on specific topics to gauge public reaction.
- Archive question-level metadata and discussion threads for research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/question-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.zhihu.com/question/265808959"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhihu question link (https://www.zhihu.com/question/<question ID>), an answer link under it, or the numeric question ID. The comments returned are on the question itself, not on its answers. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same url. 10 top-level comments per page in Zhihu's default order, each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "question_comments",
  "count": 9,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "zhihu",
  "results": [
    {
      "author_avatar_url": "https://picx.zhimg.com/v2-af9445e67fe98712cc16be0780f83e11_l.jpg?source=06d4cd63",
      "author_id": "0a0bfd6852fc183fdb647ed26095125a",
      "author_name": "低频信号",
      "id": "10324810826",
      "like_count": 1,
      "platform": "zhihu",
      "posted_at": "2022-10-20T00:52:41+00:00",
      "reply_count": 0,
      "text": "你指望那些连入门都算不上的教程能有什么用[滑稽]"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of comments returned in the current page. |
| `next_page_token` | Token to pass in the next request to fetch the subsequent page of comments, or null if on the last page. |
| `pagination.has_more` | Indicates whether additional pages of comments are available. |
| `results[].author_name` | Display name of the user who posted the comment. |
| `results[].id` | Unique identifier of the comment. |
| `results[].like_count` | Number of likes received on the comment. |
| `results[].posted_at` | Timestamp when the comment was posted, formatted in ISO 8601. |
| `results[].reply_count` | Number of direct replies to the comment. |
| `results[].text` | Text body of the comment. |

### Notes

- Accepts a full Zhihu question URL, an answer URL under the question, or just the numeric question ID.
- Returned comments belong to the question itself, not to the answers under it.
- Each page yields up to 10 top-level comments in default order.
- To retrieve the next page, pass the exact next_page_token value alongside the same url parameter.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhihu/question-comments.json`](../../../catalog/models/zhihu/question-comments.json) · Store page: https://www.sandbase.ai/model/zhihu/question-comments
