# PTT Post Details and Comments API: pricing, parameters and code examples

`ptt/post-detail` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fpost-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get the full text, interaction scores, and complete comment thread for a specific PTT post using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fpost-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ptt%2Fpost-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/post-detail", "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/post-detail', {'url': 'https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ptt/post-detail", {
  "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"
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
	result, err := c.Run(ctx, "ptt/post-detail", sandbase.Params{
		"url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ptt/post-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A PTT post link such as https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html, the url on post rows.  |

## Details

This endpoint returns the complete content, reaction metrics, and comment list from an individual PTT article. It requires a valid PTT post URL as its input parameter.

### Use cases

- Analyze reader sentiment across push and boo reactions on forum discussions.
- Archive thread contents, embedded image links, and external references for historical records.
- Measure community engagement metrics such as net push scores and comment counts.
- Extract structured user reply sequences for topic modeling and discussion flow analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/post-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A PTT post link such as https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html, the url on post rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_detail",
  "platform": "ptt",
  "results": {
    "arrow_count": 50,
    "author_id": "omanorboyo",
    "author_location": "臺灣",
    "author_name": "omanorboyo",
    "boo_count": 23,
    "comment_count": 142,
    "comments": [
      {
        "author_id": "TAKEZOU",
        "floor_number": 1,
        "is_creator": false,
        "posted_at_label": "12/21 20:43",
        "sentiment": "push",
        "tag": "推",
        "text": "才50%嗎 不是99%嗎"
      }
    ],
    "community_name": "Stock",
    "id": "M.1797856924.A.D53",
    "image_count": 2,
    "image_urls": [
      "https://i.imgur.com/M1BK9mL.gif"
    ],
    "like_count": 69,
    "links": [
      "https://news.tvbs.com.tw/world/4068264"
    ],
    "net_push_score": 46,
    "platform": "ptt",
    "posted_at": "2026-12-21T12:42:02+00:00",
    "posted_at_label": "Mon Dec 21 20:42:02 2026",
    "text": "原文標題： 輝達晶片案越查越深！美議員形容嚴重如「胰臟癌」兩高官恐得赴國會作證\n原文連結： https://news.tvbs.com.tw/world/4068264\n發布時間： 2026.12.21 11:44\n記者署名： 李庭宇\n原文內容：\n\n輝達（Nvidia）先進晶片流入中國風波持續延燒，商務部長盧特尼...",
    "title": "[新聞] 輝達晶片案越查越深！美議員形容嚴重如",
    "title_category": "新聞",
    "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Title of the post including board category tags. |
| `results.text` | Complete body text of the forum post. |
| `results.net_push_score` | Calculated score representing total pushes minus total boos. |
| `results.image_urls[]` | Direct link to an image found within the post or thread. |
| `results.comments[].floor_number` | Sequential position index of the comment within the thread. |
| `results.comments[].author_id` | Username of the account that left the comment. |
| `results.comments[].sentiment` | Reaction category of the comment, returned as push, boo, or arrow. |
| `results.comments[].text` | Content text of the comment. |

### Notes

- The input url must be a standard PTT post link containing the board name and post identifier.
- All comments are returned in a single response without requiring pagination.
- If a post has no replies, comments is returned as an empty list.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/post-detail.json`](../../../catalog/models/ptt/post-detail.json) · Store page: https://www.sandbase.ai/model/ptt/post-detail
