# Hongguo Short Drama Series Details API: pricing, parameters and code examples

`hongguo/series-detail` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fseries-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata, performance metrics, episode counts, and cast information for a Hongguo short drama using its series ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/series-detail", "url": "https://hongguoduanju.com/detail?series_id=7713932101447322649"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/series-detail', {'url': 'https://hongguoduanju.com/detail?series_id=7713932101447322649'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/series-detail", {
  "url": "https://hongguoduanju.com/detail?series_id=7713932101447322649"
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
	result, err := c.Run(ctx, "hongguo/series-detail", sandbase.Params{
		"url": "https://hongguoduanju.com/detail?series_id=7713932101447322649",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/series-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |

## Details

This endpoint returns detailed information for a single Hongguo short drama, including episode counts, ratings, hot scores, tags, and cast lists. Users supply a numeric series identifier, a website link, or an app share link. Shows still in reservation status return an empty result.

### Use cases

- Track engagement metrics such as hot scores, bookmark counts, and ratings for specific short dramas over time.
- Extract cast lists and character roles to map actor appearances across different productions.
- Verify regulatory license numbers and completion status for content catalog management.
- Index short drama plot summaries, tags, and cover images for search and discovery directories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/series-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/detail?series_id=7713932101447322649"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or https://hongguoduanju.com/player/7713932101447322649, or a share link from the app such as https://novelquickapp.com/s/<code>/, alone or inside the full share text. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series_detail",
  "platform": "hongguo",
  "results": {
    "accessible_episode_count": 5,
    "bookmark_count": 301423,
    "cast": [],
    "collected_at": "2026-12-27T08:40:00+00:00",
    "cover_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/afdcc3be55a57b57a836b852b554f41b~tplv-81nmtwyey9-superreso-aifit:1200:0.image?lk3s=253f70db&x-expires=180354...",
    "description": "顾景远在调查中发现王楚楚身世并不简单，立誓要守护她。明星表弟封路耍横、混混上门围堵，他沉着反击、震退对手。生意场上他从餐饮行业做到算力中心，与资本几番较量，一次次击败对手。顾景远打算前往瀛州，存真的师父留下预警——这盘大棋，他要怎么落子？",
    "episode_count": 119,
    "hot_score": 46667742,
    "hot_score_label": "4666万热度",
    "id": "7713932101447322649",
    "is_finished": true,
    "is_paid": false,
    "license_no": "（番茄）微短剧备字（2026）第412420号",
    "like_count": 554000,
    "like_count_estimated": true,
    "platform": "hongguo",
    "rank_labels": [],
    "rating": 9,
    "rating_count": 3833,
    "rating_scale": 10,
    "released_at": "2026-12-04T01:58:13+00:00",
    "review_count": 477,
    "season_count": 5,
    "season_id": "7688284511422909464",
    "status_label": "全119集",
    "tags": [
      "反转"
    ],
    "title": "他只做创一代第五季",
    "updated_episode_count": 119,
    "url": "https://hongguoduanju.com/detail?series_id=7713932101447322649"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The title of the short drama series. |
| `results.description` | The plot summary or synopsis of the series. |
| `results.hot_score` | The platform popularity score for the drama. |
| `results.rating` | The average viewer rating score on a scale of ten. |
| `results.rating_count` | The number of users who rated the series. |
| `results.bookmark_count` | The total number of users who saved or bookmarked the drama. |
| `results.episode_count` | The total number of episodes planned for the series. |
| `results.is_finished` | A boolean indicating whether all episodes of the drama have concluded. |
| `results.tags[]` | A genre or thematic label assigned to the series. |
| `results.license_no` | The official regulatory filing or permit number for the short drama. |

### Notes

- Accepts a raw series ID, web links from hongguoduanju.com, or mobile share links from novelquickapp.com.
- Animated and AI-generated short dramas typically return an empty cast array.
- Series that are currently in reservation status return an empty result.
- Producer information is not provided by the platform.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/series-detail.json`](../../../catalog/models/hongguo/series-detail.json) · Store page: https://www.sandbase.ai/model/hongguo/series-detail
