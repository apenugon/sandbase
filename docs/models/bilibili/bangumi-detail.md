# Bilibili Anime and Film Details API: pricing, parameters and code examples

`bilibili/bangumi-detail` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata, viewership statistics, ratings, and related seasons for a Bilibili anime, film, or series by season ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-detail", "season_id": "33802"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-detail', {'season_id': '33802'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-detail", {
  "season_id": "33802"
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
	result, err := c.Run(ctx, "bilibili/bangumi-detail", sandbase.Params{
		"season_id": "33802",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/bangumi-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `season_id` | string | yes | Season ID: the number, the ss form such as ss33802, or a link such as https://www.bilibili.com/bangumi/play/ss33802. The season_id of a bangumi_timeline row works too. An episode (ep) link is not accepted. A season…  |

## Details

This endpoint provides metadata and audience engagement metrics for a specific season of an anime, film, or documentary on Bilibili. It requires a season identifier, which can be supplied as a raw number, an 'ss' prefixed code, or a complete season URL. The response includes franchise season references but excludes the detailed episode list.

### Use cases

- Track audience engagement statistics such as total view counts, danmaku counts, and coin totals across different seasons.
- Retrieve franchise season listings to map relationships between prequels, sequels, and related media.
- Extract production staff credits, voice cast lists, and genre tags for media databases.
- Monitor user ratings and review volume for completed or airing titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"season_id": "33802"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `season_id` | string | Yes | Season ID: the number, the ss form such as ss33802, or a link such as https://www.bilibili.com/bangumi/play/ss33802. The season_id of a bangumi_timeline row works too. An episode (ep) link is not accepted. A season that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_detail",
  "platform": "bilibili",
  "results": {
    "areas": [
      "日本"
    ],
    "cast": "菜月昴：小林裕介\n爱蜜莉雅：高桥李依\n帕克：内山夕实\n雷姆：水濑祈\n拉姆：村川梨衣\n碧翠丝：新井里美\n罗兹瓦尔·L·梅札斯：子安武人\n嘉飞尔·汀泽尔：冈本信彦\n奥托·苏文：天崎滉平\n弗雷德莉卡·鲍尔曼：名冢佳织\n佩特拉·雷蒂：高野麻里佳\n琉兹·毕尔玛：田中爱美\n艾尔莎·葛兰西尔特：能登麻美子\n艾姬多娜：坂本真绫",
    "coin_count": 1457779,
    "comment_count": 459039,
    "cover_url": "https://i0.hdslb.com/bfs/bangumi/image/f2425cbdb07cc93bd0d3ba1c0099bfe78f5dc58a.png",
    "danmaku_count": 2205069,
    "description": "我一定会拯救你。\n在打倒了魔女教大罪司教「怠惰」担当——培提其乌斯·罗曼尼康帝之后，菜月昴和爱蜜莉雅又得以重新开始。\n克服了艰难的诀别，两人终于和解，然而这只是新一轮风波的序幕。\n超乎想象的绝境危机，接踵而至的残酷现实。\n少年将再次直面残酷的命运。",
    "episode_count": 13,
    "follower_count": 8102080,
    "is_finished": true,
    "is_vip_only": true,
    "latest_episode_label": "已完结, 全13话",
    "like_count": 2051145,
    "media_id": "28229233",
    "media_url": "https://www.bilibili.com/bangumi/media/md28229233/",
    "platform": "bilibili",
    "posted_at": "2020-07-08T15:00:00+00:00",
    "rating": 9.7,
    "rating_count": 126122,
    "rating_scale": 5,
    "season_id": "33802",
    "seasons": [
      {
        "badge": "大会员",
        "cover_url": "https://i0.hdslb.com/bfs/bangumi/image/3c125e1aad08643e3eff2fb7d45e740c1a052725.png",
        "episode_label": "全13话",
        "follower_count": 7105392,
        "media_id": "28224394",
        "season_id": "29590",
        "title": "第一季（新编集版）",
        "view_count": 132174061
      }
    ],
    "series_follow_text": "1055万系列追番",
    "series_id": "2118",
    "series_title": "Re：从零开始的异世界生活",
    "share_count": 142700,
    "staff": "原作: 长月达平\n导演: 渡边政治\n音乐: 末广健一郎\n人物原案: 大塚真一郎\n人物设定: 坂井久太\n系列构成: 横谷昌宏\n美术监督: 高峯义人\n色彩设计: 坂本いづみ\n总作画监督: 坂井久太\n摄影监督: 峰岸健太郎\n道具设计: 岩畑刚一、铃木典孝\n剪辑: 须藤瞳\n音响监督: 明田川仁\n音效: 古谷友二\n音乐制作...",
    "styles": [
      "小说改"
    ],
    "title": "Re：从零开始的异世界生活 第二季 前半",
    "url": "https://www.bilibili.com/bangumi/play/ss33802",
    "view_count": 173565405
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the requested season or film. |
| `results.season_id` | The unique identifier of the queried season. |
| `results.rating` | The average user rating score, which is omitted until sufficient ratings are recorded. |
| `results.view_count` | The cumulative number of views for the season. |
| `results.follower_count` | The total count of users following this release. |
| `results.is_vip_only` | Indicates whether access to the content requires a VIP subscription. |
| `results.cast` | The voice actor and character listing. |
| `results.seasons[]` | The list of all released seasons belonging to the parent series. |
| `results.seasons[].season_id` | The season identifier for an associated release in the franchise. |

### Notes

- Accepts a numeric ID, an 'ss' code such as 'ss33802', or a full season URL; episode links ('ep') are not accepted.
- Querying a nonexistent season returns an empty result object.
- The rating field is omitted until a sufficient number of user ratings are recorded.
- Episode listings are not included in this endpoint.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-detail.json`](../../../catalog/models/bilibili/bangumi-detail.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-detail
