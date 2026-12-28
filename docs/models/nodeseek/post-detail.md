# NodeSeek Post Details API: pricing, parameters and code examples

`nodeseek/post-detail` · data API · NodeSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nodeseek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nodeseek%2Fpost-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata and the full body text of a NodeSeek discussion thread using its URL or numerical ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodeseek/post-detail", "url": "https://www.nodeseek.com/post-1098962-1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nodeseek/post-detail', {'url': 'https://www.nodeseek.com/post-1098962-1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nodeseek/post-detail", {
  "url": "https://www.nodeseek.com/post-1098962-1"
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
	result, err := c.Run(ctx, "nodeseek/post-detail", sandbase.Params{
		"url": "https://www.nodeseek.com/post-1098962-1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nodeseek/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A NodeSeek post link such as https://www.nodeseek.com/post-1098962-1, or just the post number 1098962. Other forms are rejected.  |

## Details

This endpoint returns the title, complete opening text, author details, category tags, and engagement metrics for a single NodeSeek post. It requires either the full thread URL or the numeric post ID. Thread replies are excluded and must be fetched from the comments endpoint.

### Use cases

- Extract full benchmark reports and VPS reviews shared in forum discussions.
- Monitor engagement metrics such as view counts and likes on specific technical threads.
- Archive original community discussions based on known post identifiers.
- Track discussion topics started by specific forum contributors over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nodeseek/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.nodeseek.com/post-1098962-1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A NodeSeek post link such as https://www.nodeseek.com/post-1098962-1, or just the post number 1098962. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "nodeseek",
  "results": {
    "author_id": "62132",
    "author_username": "minori",
    "category": "测评",
    "category_id": "review",
    "collected_at": "2026-12-27T08:41:59+00:00",
    "comment_count": 9,
    "id": "1098962",
    "like_count": 0,
    "platform": "nodeseek",
    "posted_at": "2026-12-01T20:12:50+00:00",
    "text": ":::: tabs\n::: tab-item 💻基本信息\n```ansi\n++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++\n                          \u001b[1m硬件质量体检报告：...",
    "title": "【NQ】HostDZire SG Cloud VPS Special VPS 7o/y",
    "url": "https://www.nodeseek.com/post-1098962-1",
    "view_count": 761
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the post. |
| `results.title` | Title of the discussion thread. |
| `results.text` | Full text content of the opening post. |
| `results.author_username` | Username of the member who started the thread. |
| `results.author_id` | Unique identifier of the post author. |
| `results.category` | Display name of the category assigned to the post. |
| `results.category_id` | Short code identifying the post category. |
| `results.view_count` | Total number of views the post has accumulated. |
| `results.like_count` | Number of likes received by the opening post. |
| `results.comment_count` | Total count of replies, populated only when all replies fit on one page. |

### Notes

- Accepts either a standard thread link such as https://www.nodeseek.com/post-1098962-1 or just the numeric identifier.
- Non-standard URL formats are rejected.
- The comment_count field appears only when all thread replies fit onto a single page; multi-page threads do not return this field.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nodeseek/post-detail.json`](../../../catalog/models/nodeseek/post-detail.json) · Store page: https://www.sandbase.ai/model/nodeseek/post-detail
