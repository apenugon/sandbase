# V2EX Topic Search API: pricing, parameters and code examples

`v2ex/search` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Fsearch#inspect)

**Price:** $0.025022 per run in this example (actual price may vary) · **Modes:** sync

Search V2EX forum topics by keyword across all nodes or within a specific category. Returns matching threads with text content, authors, reply counts, and direct URLs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025022 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025022)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/search", "keyword": "python"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('v2ex/search', {'keyword': 'python'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("v2ex/search", {
  "keyword": "python"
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
	result, err := c.Run(ctx, "v2ex/search", sandbase.Params{
		"keyword": "python",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/v2ex/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `node` | string |  | Only topics in this node, by its short name, such as python, jobs or make. Leave it out for all nodes.  |
| `sort` | string |  | Order: relevance (default), newest or oldest.  |
| `keyword` | string | yes | Search words, up to 100 characters, in Chinese or English.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint searches discussion topics on V2EX matching a keyword query in Chinese or English. You can restrict the search to a specific node identifier and choose between relevance, newest, or oldest sorting. Each response delivers up to 20 topic records alongside pagination details.

### Use cases

- Monitor developer discussions and questions regarding specific programming tools.
- Track hiring postings and recruitment opportunities listed in the jobs node.
- Analyze community sentiment and troubleshooting advice for tech products.
- Gather user discussions and thread metadata for archival research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/v2ex/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "python"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words, up to 100 characters, in Chinese or English. |
| `node` | string | No | Only topics in this node, by its short name, such as python, jobs or make. Leave it out for all nodes. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: relevance (default), newest or oldest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.XamOCUnoJSiQhO_kDMkhpeAZP2T5OWtSJiuNvx8tUyPb3rNc_IQKzhXhAZylPU6aE4TAp2ybjIK0rusUoIUVS_zrny0kzaqltdEf7T9miMwx0kRJ-enlJt4Jpml5UK3PCwB4vYrE3oKnuumcdyGxnHHwU...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "v2ex",
  "results": [
    {
      "author_username": "typing",
      "category": "Python",
      "category_id": "python",
      "collected_at": "2026-12-27T08:46:56+00:00",
      "comment_count": 19,
      "id": "114961",
      "platform": "v2ex",
      "posted_at": "2014-05-29T23:51:36+00:00",
      "rank": 1,
      "text": "我想在这里请求大伙帮助我决定一个系统学习Python的计划.\r\n\r\n其实说起来我用Python有一段时间了. 用过web.py写过网络应用, 用过Blender脚本系统写过自动化的几何处理程序, 用过Python做codeforces的题目.\r\n\r\n然而我终究觉得自己用Python停留在那种语法/库函数靠Goog...",
      "title": "关于学习 Python",
      "total_count": 67447,
      "url": "https://www.v2ex.com/t/114961"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier of the topic. |
| `results[].title` | Title of the topic. |
| `results[].text` | Main text body content of the topic post. |
| `results[].author_username` | Username of the member who started the topic. |
| `results[].category` | Display name of the node where the topic resides. |
| `results[].category_id` | Short code or slug of the node category. |
| `results[].comment_count` | Total number of replies on the topic. |
| `results[].posted_at` | Timestamp indicating when the topic was posted. |
| `results[].url` | Direct link to the topic thread on V2EX. |
| `next_page_token` | Token string used to fetch the subsequent page of results. |

### Notes

- The keyword parameter supports English or Chinese text up to 100 characters.
- Omit the node parameter to search across all community categories, or provide a node short name to restrict the scope.
- To paginate, provide the next_page_token value as page_token on the following call while keeping all other parameters identical.
- Results return 20 items per page up to a ceiling of 1,000 total topics.

### Pricing

$0.025022 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/v2ex/search.json`](../../../catalog/models/v2ex/search.json) · Store page: https://www.sandbase.ai/model/v2ex/search
