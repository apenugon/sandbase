# Zhihu User Columns API: pricing, parameters and code examples

`zhihu/user-columns` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhihu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Fuser-columns#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the Zhihu columns associated with a user account using their profile link or user identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fuser-columns#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fuser-columns#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/user-columns", "url": "https://www.zhihu.com/people/jackfrued"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/user-columns', {'url': 'https://www.zhihu.com/people/jackfrued'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/user-columns", {
  "url": "https://www.zhihu.com/people/jackfrued"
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
	result, err := c.Run(ctx, "zhihu/user-columns", sandbase.Params{
		"url": "https://www.zhihu.com/people/jackfrued",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhihu/user-columns` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Zhihu user: a profile link (https://www.zhihu.com/people/<profile ID>, or /org/<profile ID> for an organisation account) or the profile ID alone, such as jackfrued. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 rows per page (the last page may hold fewer); two…  |

## Details

Retrieve columns managed or contributed to by a specific Zhihu user account. The endpoint requires a user profile link or profile token and outputs column metadata including titles, summaries, follower counts, and author information. Responses deliver up to 20 items per call with pagination tokens.

### Use cases

- Track the columns associated with specific subject matter experts on Zhihu.
- Monitor follower counts and article metrics across an author's topical collections.
- Extract column identifiers to retrieve their full article listings.
- Analyze creator profiles and their portfolio of structured reading series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/user-columns" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.zhihu.com/people/jackfrued"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Zhihu user: a profile link (https://www.zhihu.com/people/<profile ID>, or /org/<profile ID> for an organisation account) or the profile ID alone, such as jackfrued. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 rows per page (the last page may hold fewer); two neighbouring pages occasionally repeat a row, so deduplicate by id. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_columns",
  "count": 6,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "zhihu",
  "results": [
    {
      "article_count": 6,
      "author_avatar_url": "https://pica.zhimg.com/v2-2324557d52dd8cc2f4776dcb30c7c4be_l.jpg?source=d16d100b",
      "author_bio": "传道、授业、解惑，分享知识带来的快乐！\n精通 Python、C/C++、Java 等编程语言，擅长 OOAD、BDD、系统架构、网络测量、数据分析、数据挖掘；参与过多项国家自然科学基金项目和省市科技攻关项目，负责过电子政务系统、银行 KPI 系统、P2P 交易平台等项目的研发；曾在国内顶级期刊和国际会议上发表过多...",
      "author_id": "2cbf18f7e62649d8cedbd6a86a773441",
      "author_name": "Python-Jack",
      "author_url": "https://www.zhihu.com/people/jackfrued",
      "author_url_token": "jackfrued",
      "author_verification_label": "大数据分析师（高级）专项技术培训证书持证人",
      "author_verified": true,
      "comment_permission": "all",
      "contributions_count": 6,
      "cover_image_url": "https://picx.zhimg.com/v2-f9c3046a540216e1fb94263eb4334d47_720w.jpg?source=d16d100b",
      "description": "可以用代码武装大模型，让它变成强大的智能体！",
      "follower_count": 53,
      "id": "c_1890727809699276443",
      "items_count": 6,
      "like_count": 46,
      "platform": "zhihu",
      "title": "AI智能体开发",
      "type": "column",
      "updated_at": "2026-01-13T02:59:58+00:00",
      "url": "https://www.zhihu.com/column/c_1890727809699276443"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the column. |
| `results[].title` | Title of the column. |
| `results[].description` | Brief overview or summary text of the column. |
| `results[].url` | Direct web link pointing to the column. |
| `results[].follower_count` | Total number of users following the column. |
| `results[].article_count` | Total number of articles cataloged within the column. |
| `results[].like_count` | Total number of likes received by the column. |
| `results[].author_name` | Display name of the user who owns the column. |
| `next_page_token` | Token used to fetch the subsequent page of results, or null if on the last page. |

### Notes

- Accepts a full user profile link (/people/<id> or /org/<id>) or the profile identifier directly.
- Each page yields up to 20 results; pass next_page_token into page_token to retrieve the following page.
- Adjacent pages may occasionally include overlapping items, so deduplication by id is recommended.
- The next_page_token field returns null on the final page of records.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhihu/user-columns.json`](../../../catalog/models/zhihu/user-columns.json) · Store page: https://www.sandbase.ai/model/zhihu/user-columns
