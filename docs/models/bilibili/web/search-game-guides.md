# Bilibili Game Guide Search API: pricing, parameters and code examples

`bilibili/web/search-game-guides` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fweb%2Fsearch-game-guides#inspect)

**Price:** $0.001 per call · **Modes:** sync

Search game guides and strategy articles on Bilibili using keywords. Returns matching guides with author details, categorization, and engagement statistics.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fsearch-game-guides#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fweb%2Fsearch-game-guides#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/web/search-game-guides", "keyword": "原神"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/web/search-game-guides', {'keyword': '原神'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/web/search-game-guides", {
  "keyword": "原神"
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
	result, err := c.Run(ctx, "bilibili/web/search-game-guides", sandbase.Params{
		"keyword": "原神",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/web/search-game-guides` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search keyword  |
| `page_num` | integer |  | One-based page number  |
| `page_size` | integer |  | Items per page  |

## Details

This API retrieves a paginated list of Bilibili game guides matching a text keyword query. Each result includes article metadata such as title, summary, cover image, and category, alongside the associated game name and ID. It also supplies author information and metrics like view and upvote counts.

### Use cases

- Monitor community strategies and patch notes for specific video games.
- Track engagement levels such as views and upvotes across gaming guides.
- Index Bilibili gaming articles by keyword for discovery feeds or portals.
- Identify top guide authors and content creators covering a specific title.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/web/search-game-guides" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "原神"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search keyword |
| `page_num` | integer | No | One-based page number |
| `page_size` | integer | No | Items per page |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "code": 0,
  "data": [
    {
      "aid": 7995495,
      "article_id": "1602991987478027",
      "article_title": "《原神》更新说明",
      "content_type": 1,
      "cover_image": "//i0.hdslb.com/bfs/article/dae56a208d65096a793f4da8cebcf2f9b6b8805d.png",
      "game_base_id": 103496,
      "game_name": "原神",
      "publish_time": 1603076032000,
      "strategy_category": "游戏资讯",
      "strategy_summary": "亲爱的旅行者，《原神》全球同步公测（PS4、iOS、Android、PC）现已开启。「闪焰的驻足」祈愿即将开启！「闪焰的驻足」祈愿即将开启，「逃跑的太阳·可莉(火)」概率UP！亲爱的旅行者：活动祈愿「闪焰的驻足」即将开启，旅行者可以在这里获得更多角色与武器，组建强大的队伍！活动祈愿「闪焰的驻足」即将开启（祈愿解锁...",
      "up_count": 3,
      "user_avatar": "//i2.hdslb.com/bfs/face/853c4a846793dfbdafd8f16a40d6d8065bdb7c6f.jpg",
      "user_id": 401742377,
      "user_name": "原神",
      "view_count": 8492
    }
  ],
  "message": "成功",
  "request_id": "814147b42535448aab84d3da71be5348",
  "ts": 1798346883224
}
```

### Response fields

| Field | Meaning |
|---|---|
| `code` | Response status code, where 0 indicates success. |
| `data[].aid` | Archive identifier for the guide article. |
| `data[].article_title` | Headline title of the game guide. |
| `data[].game_name` | Name of the video game associated with the guide. |
| `data[].publish_time` | Publication timestamp in milliseconds since the Unix epoch. |
| `data[].strategy_category` | Classification tag for the guide, such as beginner guide or news. |
| `data[].strategy_summary` | Short text excerpt summarizing the guide content. |
| `data[].up_count` | Total number of likes or upvotes received by the guide. |
| `data[].user_name` | Display name of the author who posted the guide. |
| `data[].view_count` | Total number of views accumulated by the guide. |

### Notes

- The keyword parameter specifies the search term used to match relevant game guides.
- Pagination is controlled using one-based page_num and page_size parameters.
- Timestamps such as publish_time and ts are represented as millisecond Unix integers.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/web/search-game-guides.json`](../../../../catalog/models/bilibili/web/search-game-guides.json) · Store page: https://www.sandbase.ai/model/bilibili/web/search-game-guides
