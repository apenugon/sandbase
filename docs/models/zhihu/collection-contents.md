# Zhihu Collection Contents API: pricing, parameters and code examples

`zhihu/collection-contents` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhihu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Fcollection-contents#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List items saved within a public Zhihu collection using its web URL or numeric ID. The endpoint returns answers, articles, pins, and videos with engagement metrics and excerpts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fcollection-contents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fcollection-contents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/collection-contents", "url": "https://www.zhihu.com/collection/19705567"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/collection-contents', {'url': 'https://www.zhihu.com/collection/19705567'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/collection-contents", {
  "url": "https://www.zhihu.com/collection/19705567"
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
	result, err := c.Run(ctx, "zhihu/collection-contents", sandbase.Params{
		"url": "https://www.zhihu.com/collection/19705567",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhihu/collection-contents` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A public Zhihu collection: its link (https://www.zhihu.com/collection/<digits>) or the numeric ID, the id of a user_collections row. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 rows per page (the last page may hold fewer); two…  |

## Details

Retrieve items stored in any public Zhihu collection using its web link or numeric collection identifier. The endpoint provides paginated answers, articles, pins, and videos along with author profiles, interaction counts, and text excerpts. Results arrive 20 entries per page in Zhihu's display order.

### Use cases

- Back up curated reading lists and educational resources compiled by Zhihu users.
- Monitor newly added answers and articles within specific subject-matter collections.
- Analyze engagement metrics such as likes and comments across popular curated content.
- Extract author profile details and reference links across targeted collections.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/collection-contents" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.zhihu.com/collection/19705567"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A public Zhihu collection: its link (https://www.zhihu.com/collection/<digits>) or the numeric ID, the id of a user_collections row. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 rows per page (the last page may hold fewer); two neighbouring pages occasionally repeat a row, so deduplicate by id. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "collection_contents",
  "count": 20,
  "next_page_token": "pt1.RSGRgNqhr7hLlgUDSwIRBm2XLvAwjj80TS9K_A_5Yb4ayIikHzAVU9C3TxtYGp59_fKDWY8idhhoc3lijO12WcMEHuVfgMUNDWT75aFMAW-6VNioe9cECa_PqUkbkG0lZb93Qzc_AHgMvhItOs0PGRpoS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhihu",
  "results": [
    {
      "added_at": "2026-12-17T10:48:27+00:00",
      "author_avatar_url": "https://picx.zhimg.com/v2-4b739c6b64f130c102da946c5f5efba8_l.jpg?source=0df5f383",
      "author_bio": "get the heck out\n没有简介",
      "author_gender": "male",
      "author_id": "58a23d1e2436c3922d1ac22a2a240a23",
      "author_name": "张飞龙",
      "author_url": "https://www.zhihu.com/people/feilongzhang",
      "author_url_token": "feilongzhang",
      "author_verified": false,
      "comment_count": 71,
      "content_html": "<p data-pid=\"Qmz6hBud\">四种不同的墨西哥人</p><p data-pid=\"29IPyQGp\">1:美国影视剧里的墨西哥人</p><p data-pid=\"eEDRw4d3\">2:现实中的墨西哥人</p><p data-pid=\"AqW9A8qP\">3:墨西哥影视剧里的墨西哥人</p><fi...",
      "excerpt": "四种不同的墨西哥人 1:美国影视剧里的墨西哥人 2:现实中的墨西哥人 3:墨西哥影视剧里的墨西哥人 [图片] 4:政治竞选里的墨西哥人。政客在拉票时为了标榜自己贴近底层人民、“代表弱势群体”，广告里刻意只找皮肤较深、看起来像传统农民或劳工的群众出镜，而平时电视上的那些金发白人所谓的俊男美女精英在选举广告里瞬间消失...",
      "id": "2116968022032266639",
      "like_count": 374,
      "platform": "zhihu",
      "posted_at": "2026-12-17T10:48:27+00:00",
      "question_id": "275511192",
      "text": "四种不同的墨西哥人\n1:美国影视剧里的墨西哥人\n2:现实中的墨西哥人\n3:墨西哥影视剧里的墨西哥人\n\n4:政治竞选里的墨西哥人。政客在拉票时为了标榜自己贴近底层人民、“代表弱势群体”，广告里刻意只找皮肤较深、看起来像传统农民或劳工的群众出镜，而平时电视上的那些金发白人所谓的俊男美女精英在选举广告里瞬间消失了。\n你...",
      "thanks_count": 11,
      "title": "为何拉丁美洲很少听说有种族问题？",
      "type": "answer",
      "updated_at": "2026-12-18T11:26:14+00:00",
      "url": "https://www.zhihu.com/question/275511192/answer/2116968022032266639"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of items returned in the current response page. |
| `next_page_token` | Opaque cursor string passed into subsequent calls to retrieve the next page. |
| `results[].id` | Unique identifier of the collected item. |
| `results[].type` | Format of the entry, such as an answer, article, pin, or video. |
| `results[].title` | Title of the article or the parent question title for answers. |
| `results[].author_name` | Display name of the user who authored the item. |
| `results[].like_count` | Total number of likes received by the item. |
| `results[].comment_count` | Total number of comments left on the item. |
| `results[].added_at` | Timestamp showing when the entry was placed into the collection. |
| `results[].url` | Direct URL to the original content item on Zhihu. |

### Notes

- Accepts a standard public collection link (e.g., https://www.zhihu.com/collection/<digits>) or its numeric identifier directly.
- Pagination returns 20 items per call; pass next_page_token as page_token to advance until no token is returned.
- Neighboring pages occasionally repeat a record, so deduplicate entries by results[].id.
- Content fields often contain only text excerpts rather than complete text bodies.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhihu/collection-contents.json`](../../../catalog/models/zhihu/collection-contents.json) · Store page: https://www.sandbase.ai/model/zhihu/collection-contents
