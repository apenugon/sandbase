# Weibo Article Details API: pricing, parameters and code examples

`weibo/article-detail` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Farticle-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get the text, media, reader counts, and author information of a single Weibo article using its URL or article ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Farticle-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Farticle-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/article-detail", "url": "https://weibo.com/ttarticle/p/show?id=2309404786134948643314"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/article-detail', {'url': 'https://weibo.com/ttarticle/p/show?id=2309404786134948643314'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/article-detail", {
  "url": "https://weibo.com/ttarticle/p/show?id=2309404786134948643314"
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
	result, err := c.Run(ctx, "weibo/article-detail", sandbase.Params{
		"url": "https://weibo.com/ttarticle/p/show?id=2309404786134948643314",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/article-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An article link, such as https://weibo.com/ttarticle/p/show?id=2309404786134948643314, or its 22-digit ID, which starts with 2309. The article_url of a user_articles row works as it is. Anything else returns 422.  |

## Details

This endpoint returns the title, plain text, HTML body, images, and view counts of a Weibo article alongside author profile metadata. It requires an article URL or its 22-digit numeric identifier. If an article is restricted to followers or requires a fee, text ends where a logged-out reader stops and truncation flags indicate the restriction.

### Use cases

- Archive long-form Weibo articles into internal document repositories.
- Extract article text and embedded image links for sentiment analysis and topic modeling.
- Monitor readership metrics and author statistics across syndicated editorial pieces.
- Obtain the linked post identifier to retrieve comments, likes, and repost counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/article-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://weibo.com/ttarticle/p/show?id=2309404786134948643314"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An article link, such as https://weibo.com/ttarticle/p/show?id=2309404786134948643314, or its 22-digit ID, which starts with 2309. The article_url of a user_articles row works as it is. Anything else returns 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article_detail",
  "platform": "weibo",
  "results": {
    "author_avatar_url": "https://tvax4.sinaimg.cn/crop.0.0.1023.1023.180/001iSkh5ly8h8v0qh6lxyj60sg0sfq4l02.jpg?KID=imgbed,tva&Expires=1798394392&ssig=1l5ixvTcG9",
    "author_bio": "我是博物学科普杂志，买杂志去报刊亭、邮局、天猫“博物文创玩具旗舰店 ”，买博物文创去淘宝“博物小馆自然市集”",
    "author_follower_count": 13016815,
    "author_following_count": 224,
    "author_id": "1195054531",
    "author_name": "博物杂志",
    "author_username": "博物杂志",
    "author_verified": true,
    "author_verified_reason": "博物杂志官方微博",
    "author_verified_type": "organization",
    "cover_image_url": "https://wx1.sinaimg.cn/large/001iSkh5ly1h3qh2z3dvoj60rs0fmjtn02.jpg",
    "id": "2309404786134948643314",
    "image_count": 15,
    "image_urls": [
      "https://wx4.sinaimg.cn/large/001iSkh5ly1h3qg65uylsj61hc0u0n3i02.jpg"
    ],
    "is_truncated": false,
    "links": [
      "https://mall.bilibili.com/detail.html?noTitleBar=1#itemsId=10087447"
    ],
    "links_detail": [
      {
        "title": "https://mall.bilibili.com/detail.html?noTitleBar=1#itemsId=10087447",
        "url": "https://mall.bilibili.com/detail.html?noTitleBar=1#itemsId=10087447"
      }
    ],
    "platform": "weibo",
    "post_id": "4786134950871740",
    "post_url": "https://weibo.com/1195054531/LA8Ll3EMk",
    "posted_at": "2022-06-30T11:02:36+00:00",
    "text": "欢迎收看《巨口鲨“绵绵”档案大公开》第一集——“绵绵”是谁？\n本栏目将为大家揭秘巨口鲨这一神秘物种的“背后故事”，独家内容，首次公开。\n故事要从去年讲起。2021年3月13日，人们在福建省连江县发现了一只长相怪异的鱼。经过鉴定，它是目前全世界被人类记录的最小的一只雌性巨口鲨。\n在解剖过程中，我们发现它全身的皮肤、...",
    "text_html": "<p><span style=\"background-color:rgb(255,255,255);color:rgb(34,34,34);font-size:16px;letter-spacing:1px;\">欢迎收看《巨口鲨“绵绵”档案大公开》第一集——“绵绵”是谁？</span></p>\n<p><span ...",
    "title": "“绵绵” 是谁？",
    "url": "https://weibo.com/ttarticle/p/show?id=2309404786134948643314",
    "view_count": 930000,
    "view_count_label": "93万+"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The headline of the article. |
| `results.text` | The body of the article represented as plain text. |
| `results.text_html` | The body of the article formatted with HTML tags. |
| `results.is_truncated` | A boolean indicating whether the body text is cut short due to follower or fee restrictions. |
| `results.post_id` | The identifier of the corresponding Weibo status used to look up likes, comments, and reposts. |
| `results.view_count` | The total read count, rounded for values exceeding 100,000. |
| `results.view_count_label` | The raw localized text string displaying view totals. |
| `results.image_urls[]` | A direct image link for each visual asset contained in the article. |
| `results.author_name` | The display name of the account that posted the article. |

### Notes

- The url input accepts either a full article URL or a 22-digit identifier starting with 2309; any other format returns an HTTP 422 error.
- View counts exceeding 100,000 are rounded, while view_count_label contains the original textual representation.
- Comments, reposts, and likes attach to the status rather than the article itself and require querying the post detail endpoint using post_id.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/article-detail.json`](../../../catalog/models/weibo/article-detail.json) · Store page: https://www.sandbase.ai/model/weibo/article-detail
