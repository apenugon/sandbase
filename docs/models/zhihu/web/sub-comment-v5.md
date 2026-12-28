# Zhihu Sub Comments API: pricing, parameters and code examples

`zhihu/web/sub-comment-v5` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/zhihu.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Fweb%2Fsub-comment-v5#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns replies to a specific Zhihu comment. Supports pagination through limit and offset parameters alongside custom sorting options.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fweb%2Fsub-comment-v5#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fweb%2Fsub-comment-v5#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/web/sub-comment-v5", "comment_id": "11586819658"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/web/sub-comment-v5', {'comment_id': '11586819658'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/web/sub-comment-v5", {
  "comment_id": "11586819658"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "zhihu/web/sub-comment-v5", sandbase.Params{
		"comment_id": "11586819658",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhihu/web/sub-comment-v5` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | string |  | Number of comments per page  |
| `offset` | string |  | Offset/Page Number  |
| `order_by` | string |  | Sort  |
| `comment_id` | string | yes | Comment ID  |

## Details

Fetch reply threads for a specific Zhihu comment by passing `comment_id`. You can configure sorting and pagination with `order_by`, `limit`, and `offset`.

### Use cases

- Read nested replies under a specific Zhihu comment.
- Track discussion threads within popular discussion topics.
- Collect detailed sub-comment interactions for sentiment analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/web/sub-comment-v5" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "<comment_id>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | Comment ID |
| `limit` | string | No | Number of comments per page |
| `offset` | string | No | Offset/Page Number |
| `order_by` | string | No | Sort |

### Notes

- `comment_id` is required to specify the parent comment.
- Use `limit` and `offset` to manage pagination.
- Use `order_by` to control the sort order of sub-comments.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Zhihu AI Search Stream](/apis/zhihu/web/ai-search-stream): Returns streaming AI search results from Zhihu based on a query prompt.
- [Zhihu Answer Details](/apis/zhihu/web/answer-detail): Retrieves detailed information for a specific Zhihu answer using its numeric ID, including answer text, timestamps, and share links.
- [Zhihu Article Search](/apis/zhihu/web/article-search-v3): Search Zhihu articles and answers by keyword and get titles, excerpts, authors, vote and comment counts, with sorting, content type and time filters plus offse…

---
Machine-readable: [`catalog/models/zhihu/web/sub-comment-v5.json`](../../../../catalog/models/zhihu/web/sub-comment-v5.json) · Store page: https://www.sandbase.ai/model/zhihu/web/sub-comment-v5
