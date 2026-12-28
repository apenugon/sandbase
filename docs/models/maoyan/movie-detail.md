# Maoyan Film Details API: pricing, parameters and code examples

`maoyan/movie-detail` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata, ratings, cast lists, and box office performance for a specific film on Maoyan using its identifier or web URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmovie-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmovie-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/movie-detail", "movie_id": "1552906"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/movie-detail', {'movie_id': '1552906'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/movie-detail", {
  "movie_id": "1552906"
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
	result, err := c.Run(ctx, "maoyan/movie-detail", sandbase.Params{
		"movie_id": "1552906",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/movie-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `movie_id` | string | yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or…  |

## Details

This endpoint returns comprehensive movie details from Maoyan, including localized titles, release schedules, genre classifications, and full cast rosters. It also supplies theatrical box office totals, audience rating distributions, and links to promotional trailers and stills. Requests require a Maoyan film ID or a direct web link.

### Use cases

- Track total and first-week box office earnings for theatrical releases across mainland China.
- Retrieve cast and crew rosters with character names, job roles, and profile image links.
- Analyze audience satisfaction through composite review scores and tiered rating distributions.
- Collect promotional visual assets including video trailers, poster covers, and photo galleries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/movie-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"movie_id": "1552906"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `movie_id` | string | Yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or https://www.maoyan.com/films/1552906. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "movie_detail",
  "platform": "maoyan",
  "results": {
    "aliases": [],
    "board_label": "2026年11月中国大陆票房榜 Top1",
    "box_office_first_week": 280040000,
    "box_office_total": 832890000,
    "box_office_yesterday_rank": 5,
    "cast": [
      "张译"
    ],
    "cast_and_crew": [
      {
        "avatar_url": "https://p0.pipi.cn/mediaplus/bigdata_crawler_media/e429586e6e38d35c296b1b9f2d5bda0a509f0.jpg?imageMogr2/thumbnail/2500x2500%3E",
        "english_name": "Sicheng Chen",
        "id": "28816",
        "job_label": "导演",
        "name": "陈思诚",
        "url": "https://m.maoyan.com/asgard/celebrity/28816"
      }
    ],
    "collected_at": "2026-12-27T08:41:16+00:00",
    "comment_count": 32165,
    "countries": [
      "中国大陆"
    ],
    "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429589aea4b81e327392a78653c491a0764b.jpg?imageMogr2/quality/80",
    "currency": "CNY",
    "description": "1971冰城色魔案、1983特大杀人抢劫案、1998公交车爆炸案、2016系列强奸杀人案……从不被重视的技术员，到屡开先例的痕检专家，崔寻（张译 饰）潜心多年，坚守一线，与法医黄仁德（马丽 饰）、刑警王卫国（陈明昊 饰）等联手破获重案要案，创造多项世界先例。一双看穿迷雾的眼，一颗“为人民服务”的心，一段又一段艰难...",
    "directors": [
      "陈思诚"
    ],
    "duration_sec": 8400,
    "duration_seconds": 8400,
    "english_title": "TRACES OF JUSTICE",
    "genres": [
      "犯罪"
    ],
    "id": "1552906",
    "is_on_sale": true,
    "languages": [
      "国语"
    ],
    "min_price_label": "19.9元起",
    "photo_count": 150,
    "photo_urls": [
      "https://p0.pipi.cn/mediaplus/friday_image_fe/e429586e5296e35be772a92f4b573a2f5966a.jpg?imageMogr2/thumbnail/2500x2500%3E"
    ],
    "platform": "maoyan",
    "rating": 9.6,
    "rating_count": 123741,
    "rating_distribution": [
      {
        "percent": 90.1,
        "score_max": 10,
        "score_min": 9
      }
    ],
    "rating_label": "猫眼购票评分",
    "rating_scale": 10,
    "release_date": "2026-10-01",
    "release_label": "2026-10-01 09:00中国大陆上映",
    "status": "showing",
    "tagline": "国庆必看！真实重案解封！",
    "title": "神探之痕迹",
    "trailer_thumbnail_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429589a8015c2fcf40511a9a93ff0df8f017.png?imageMogr2/quality/80",
    "trailer_title": "电影《神探之痕迹》发布“勋章”版预告 张译马丽陈明昊联袂演绎真实大案",
    "trailer_url": "https://vod.pipi.cn/fec9203cvodtransbj1251246104/31a4ea005001834822233825784/v.f42905.mp4",
    "type_label": "电影",
    "url": "https://m.maoyan.com/asgard/movie/1552906"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier for the film on Maoyan. |
| `results.title` | Primary localized title of the film. |
| `results.box_office_total` | Cumulative box office earnings reported in Chinese yuan. |
| `results.rating` | Average audience rating score on a 10-point scale. |
| `results.rating_distribution[]` | List of score ranges along with their corresponding percentage of total ratings. |
| `results.cast_and_crew[].name` | Name of the cast or crew member. |
| `results.cast_and_crew[].job_label` | Production role or professional title for the person. |
| `results.trailer_url` | Direct URL to the featured video trailer file. |
| `results.is_on_sale` | Indicates whether tickets are actively being sold for the title. |

### Notes

- Accepts numeric film IDs or full URLs from supported domains including m.maoyan.com and www.maoyan.com.
- Requests for films that do not exist return an empty results object.
- Input strings that do not match supported ID formats or URL patterns are rejected.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/movie-detail.json`](../../../catalog/models/maoyan/movie-detail.json) · Store page: https://www.sandbase.ai/model/maoyan/movie-detail
