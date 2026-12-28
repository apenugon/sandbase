# Fanqie Novel Book Details API: pricing, parameters and code examples

`fanqie/book-detail` · data API · Fanqie Novel · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fanqie-novel.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fanqie%2Fbook-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata for a Fanqie Novel book using its book identifier or page link. Returns author information, chapter counts, reading statistics, categories, tags, and synopsis text.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fanqie%2Fbook-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fanqie%2Fbook-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fanqie/book-detail", "book_id": "7654593151348247614"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fanqie/book-detail', {'book_id': '7654593151348247614'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fanqie/book-detail", {
  "book_id": "7654593151348247614"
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
	result, err := c.Run(ctx, "fanqie/book-detail", sandbase.Params{
		"book_id": "7654593151348247614",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fanqie/book-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `book_id` | string | yes | Novel number, such as 7654593151348247614, or the novel's fanqienovel.com link.  |

## Details

This endpoint provides metadata for a specific novel on Fanqie Novel. It accepts a unique novel identifier or full fanqienovel.com URL and outputs author names, total word count, publication status, reader statistics, and the latest chapter title. Users can also retrieve genre classifications, tag lists, and cover image links.

### Use cases

- Track ongoing novel completion status and latest chapter releases.
- Aggregate genre tags and word counts for web novel market research.
- Display reader engagement metrics and synopses inside reading list applications.
- Verify novel metadata using either raw book IDs or web links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fanqie/book-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"book_id": "7654593151348247614"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `book_id` | string | Yes | Novel number, such as 7654593151348247614, or the novel's fanqienovel.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "book_detail",
  "platform": "fanqie",
  "results": {
    "author_name": "我时糕手",
    "book_id": "7654593151348247614",
    "category": "西方奇幻",
    "chapter_count": 513,
    "collected_at": "2026-12-27T16:39:33+08:00",
    "description": "穿越到诡异横行的异界，林恩发现自己成了一尊神力枯竭，即将消散的野鸡伪神。\n教堂外，不可名状的恐怖怪物正在撞门，绝望的倒计时开始。\n为了自救，林恩咬牙捏造了一款名为《古神苏醒》的全息VR网游，从蓝星召唤了一批硬核玩家当信徒。\n本以为这群玩家会在诡异的折磨下瑟瑟发抖，结果事情的发展完全失控了……\n玩家A（狂热）：“兄...",
    "image_url": "https://p6-novel-sign.byteimg.com/novel-pic/p2o38e0ac3221c93d255029503b040bb825~tplv-resize:225:300.image?lk3s=191c1ecc&x-expires=1798169329&x-signature=X7Lu...",
    "last_chapter_title": "第513章 哪来的难民？",
    "platform": "fanqie",
    "read_count": 568188,
    "status": "连载中",
    "tags": [
      "西方奇幻"
    ],
    "title": "人在诡异，靠第四天灾登顶至高",
    "updated_at": "2026-12-23T21:08:18+08:00",
    "url": "https://fanqienovel.com/page/7654593151348247614",
    "word_count": 1105978
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific action identifier returned by the API. |
| `platform` | The source platform name for the requested novel. |
| `results.book_id` | The unique numerical identifier of the novel. |
| `results.title` | The main title of the novel. |
| `results.author_name` | The display name of the novel author. |
| `results.chapter_count` | The total number of published chapters. |
| `results.read_count` | The total number of readers recorded for the novel. |
| `results.status` | The serialization status indicating whether the book is ongoing or finished. |
| `results.tags[]` | The genre and theme keywords associated with the novel. |
| `results.word_count` | The total Chinese character or word count of the novel. |

### Notes

- The book_id parameter accepts either the numeric book ID or a complete fanqienovel.com URL.
- Timestamp fields like collected_at and updated_at include timezone offsets.
- Cover image URLs include temporary authorization tokens and signature parameters.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fanqie/book-detail.json`](../../../catalog/models/fanqie/book-detail.json) · Store page: https://www.sandbase.ai/model/fanqie/book-detail
