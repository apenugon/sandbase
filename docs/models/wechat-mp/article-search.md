# WeChat MP Official Account Article Search API: pricing, parameters and code examples

`wechat-mp/article-search` · data API · WeChat MP · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wechat-mp.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wechat-mp%2Farticle-search#inspect)

**Price:** $0.012–$0.06 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search WeChat Official Account articles by keyword with filters for category and date range. Returns article titles, links, summaries, and account names.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.012 |
| limit=20 | 0.012 |
| limit=100 | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Farticle-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wechat-mp%2Farticle-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wechat-mp/article-search", "keyword": "城市更新"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wechat-mp/article-search', {'keyword': '城市更新'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wechat-mp/article-search", {
  "keyword": "城市更新"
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
	result, err := c.Run(ctx, "wechat-mp/article-search", sandbase.Params{
		"keyword": "城市更新",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wechat-mp/article-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies the search term across WeChat Official Account actions, including searching articles (article_search), accounts (account_search), mini programs (mini_program_search), search auto-suggestions…  |
| `category` | string |  | Filters articles by category in the article_search action. Allowed values are ALL, LATEST, HOT, FOLLOWED, and RECENT_READ. Note that FOLLOWED and RECENT_READ depend on account state; because your personal WeChat login…  |
| `sub_type` | string |  | A compatibility alias for category in article_search that accepts the same five category values (automatically converted to uppercase). If both category and sub_type are provided, category takes precedence.  |
| `date_range` | string |  | Filters articles by post time: any_time (no limit, the same as omitting it), last_24_hours (the past 24 hours), last_7_days (the past 7 days) or last_6_months (the past six months). With category=LATEST alone, articles…  |

## Details

This endpoint retrieves article records from WeChat Official Accounts based on a target search keyword. You can narrow results using predefined categories and time windows, and configure the return row limit. Each record includes the article headline, excerpt, account name, post time, and link.

### Use cases

- Track media coverage and brand mentions across WeChat Official Accounts.
- Monitor public policy and urban development news using specific industry keywords.
- Gather market intelligence on competitor announcements and releases.
- Feed news aggregators with targeted articles from public WeChat feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wechat-mp/article-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "城市更新"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term across WeChat Official Account actions, including searching articles (article_search), accounts (account_search), mini programs (mini_program_search), search auto-suggestions (search_suggestions), and trend indices (wechat_index). It does not search personal WeChat chats. |
| `category` | string | No | Filters articles by category in the article_search action. Allowed values are ALL, LATEST, HOT, FOLLOWED, and RECENT_READ. Note that FOLLOWED and RECENT_READ depend on account state; because your personal WeChat login session is not passed, these options are not guaranteed to work and will not read your personal subscription or reading history. |
| `date_range` | string | No | Filters articles by post time: any_time (no limit, the same as omitting it), last_24_hours (the past 24 hours), last_7_days (the past 7 days) or last_6_months (the past six months). With category=LATEST alone, articles published very recently may not show up yet; to get the newest ones, also pass date_range=last_24_hours. When few articles in that period contain your keyword, the results also include loosely related articles, so check the title or summary for your keyword. |
| `sub_type` | string | No | A compatibility alias for category in article_search that accepts the same five category values (automatically converted to uppercase). If both category and sub_type are provided, category takes precedence. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article_search",
  "count": 15,
  "platform": "wechat_oa",
  "results": [
    {
      "account_name": "飙马商业地产",
      "cover_image_url": "https://mmbiz.qpic.cn/mmbiz_jpg/GWqwasjINJp8rhias25JiaGdvq5HeAeaekxfzMibgvJCZud3ZJUJIAFQpeYEWjdVTKFhOJWjmzoSHtPoVpt2sIiawDLVjLCicQBxwKQJGib6MIdn8/0?wx_fmt=jpeg",
      "platform": "wechat_oa",
      "posted_at": "2026-12-25T05:55:38+00:00",
      "summary": "2026年，城市工作成效明显：实现全国设市城市体检全覆盖，预计全年实施城市更新项目近4.8万个；改造城镇老旧小区2.7万个，更新和加装电梯18万台，增设停车位17.5万个、充电桩3万个；",
      "title": "2027年城市更新重点任务",
      "url": "http://mp.weixin.qq.com/s?__biz=MzA4NDYxNTUzNQ==&mid=2655842150&idx=3&sn=658f04ea9efc3d034cdd95273be8d708&chksm=8533e0b38a2634db2fe9c10a2f2d4fbacf18dcfd289b6..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific operation executed for the request. |
| `count` | The total number of article records returned in the response. |
| `results[].account_name` | The name of the WeChat Official Account that posted the article. |
| `results[].cover_image_url` | The image link for the article thumbnail or cover image. |
| `results[].posted_at` | The ISO 8601 timestamp when the article was posted. |
| `results[].summary` | A brief text preview or excerpt of the article content. |
| `results[].title` | The title of the WeChat Official Account article. |
| `results[].url` | The direct web link to read the article. |

### Notes

- The limit parameter accepts an integer between 1 and 100, defaulting to 20.
- Valid values for date_range include any_time, last_24_hours, last_7_days, and last_6_months.
- The FOLLOWED and RECENT_READ category options depend on personal account state and will not reflect personal subscription history.
- Fields such as id, relative_time, and kind are absent from most responses.

### Pricing

$0.012 per block of 20 rows: the default 20 rows cost $0.012, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wechat-mp/article-search.json`](../../../catalog/models/wechat-mp/article-search.json) · Store page: https://www.sandbase.ai/model/wechat-mp/article-search
