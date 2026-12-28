# Juejin Article Details API: pricing, parameters and code examples

`juejin/article-detail` · data API · Juejin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/juejin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=juejin%2Farticle-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get full article content, metadata, and author information from Juejin using an article URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=juejin%2Farticle-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=juejin%2Farticle-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "juejin/article-detail", "url": "https://juejin.cn/post/7714118505072017408"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('juejin/article-detail', {'url': 'https://juejin.cn/post/7714118505072017408'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("juejin/article-detail", {
  "url": "https://juejin.cn/post/7714118505072017408"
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
	result, err := c.Run(ctx, "juejin/article-detail", sandbase.Params{
		"url": "https://juejin.cn/post/7714118505072017408",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/juejin/article-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Juejin article link such as https://juejin.cn/post/7714118505072017408, or just the article ID in it. Other forms are rejected before any charge.  |

## Details

This endpoint returns the complete details of a single Juejin post, including body content in plain text and HTML format. It provides author metadata, tags, cover image URLs, and timestamps. You supply either a full post URL or just the numeric article ID.

### Use cases

- Extract plain text and HTML body content for offline technical documentation.
- Track developer articles and associated technical tags for topic research.
- Archive author metadata and post timestamps for developer profile analysis.
- Collect article cover image links and titles for content aggregation dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/juejin/article-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://juejin.cn/post/7714118505072017408"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Juejin article link such as https://juejin.cn/post/7714118505072017408, or just the article ID in it. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article_detail",
  "platform": "juejin",
  "results": {
    "author_id": "2955079655907879",
    "author_name": "狗头大军之江苏分军",
    "collected_at": "2026-12-27T08:40:45+00:00",
    "cover_url": "https://p9-xtjj-sign.byteimg.com/tos-cn-i-73owjymdk6/83dfdf4010c4471a9c74841e1da6bf9c~tplv-73owjymdk6-jj-mark-v1:0:0:0:0:5o6Y6YeR5oqA5pyv56S-5Yy6IEAg54uX5aS0...",
    "id": "7714118505072017408",
    "platform": "juejin",
    "posted_at": "2026-12-01T07:53:58+00:00",
    "tags": [
      "后端"
    ],
    "text": "本帅背景介绍 \n 我大概是2024年毕业的，大学是在南京上的。今年9月份，我刚好25岁。\n今年4月份左右，我开始和公司谈离职。因为一些原因，公司当时没有正式让我离开。后来我的人虽然已经不怎么去公司了，但还会帮忙处理一些事情，主要是维护我毕业前写的一个软件。 \n 这个软件具体是什么，我暂时不太想说，不是故意吊大家胃...",
    "text_html": "<h2>本帅背景介绍</h2>\n<p>我大概是2024年毕业的，大学是在南京上的。今年9月份，我刚好25岁。\n今年4月份左右，我开始和公司谈离职。因为一些原因，公司当时没有正式让我离开。后来我的人虽然已经不怎么去公司了，但还会帮忙处理一些事情，主要是维护我毕业前写的一个软件。</p>\n<p>这个软件具体是什么，我...",
    "title": "前端转行干能干什么？我转行试了下（被迫）",
    "url": "https://juejin.cn/post/7714118505072017408"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the Juejin article. |
| `results.title` | Title of the article. |
| `results.text` | Article body formatted as plain text. |
| `results.text_html` | Article body formatted with original HTML markup. |
| `results.author_id` | Unique identifier of the author's user profile. |
| `results.author_name` | Display name of the author. |
| `results.posted_at` | Timestamp indicating when the article appeared on the platform. |
| `results.tags[]` | Topic tag assigned to the article. |
| `results.cover_url` | URL of the article's main cover image. |

### Notes

- The url parameter accepts either a full Juejin post link or just the numeric post ID.
- Unsupported URL formats or invalid identifiers return an error.
- Post comments are excluded from this response.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/juejin/article-detail.json`](../../../catalog/models/juejin/article-detail.json) · Store page: https://www.sandbase.ai/model/juejin/article-detail
