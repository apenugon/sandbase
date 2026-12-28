# Bilibili Anime and Film Rankings API: pricing, parameters and code examples

`bilibili/bangumi-ranking` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-ranking#inspect)

**Price:** $0.0675 per run in this example (actual price may vary) · **Modes:** sync

List top-ranking anime, movies, documentaries, and TV series on Bilibili based on popularity over the past 3 or 7 days.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0675 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0675)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-ranking", {});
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
	result, err := c.Run(ctx, "bilibili/bangumi-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/bangumi-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `days` | integer |  | Period of the chart in days: 3 (default) or 7.  |
| `season_type` | string |  | Which chart: anime (default), chinese_anime, movie, documentary or tv.  |

## Details

Retrieve ranked popularity charts for productions on Bilibili, including Japanese anime, Chinese animation, movies, documentaries, and television series. Requests accept a category selector and a calculation period of 3 or 7 days. Each item provides ranking positions, viewer metrics, release labels, and season identifiers.

### Use cases

- Track trending Japanese and Chinese animated series on Bilibili across recent days.
- Monitor viewer engagement metrics such as total views and danmaku counts for ranked films.
- Identify popular TV series and documentaries to evaluate audience entertainment trends.
- Extract season identifiers from top charts to look up full episode lists and show details.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `days` | integer | No | Period of the chart in days: 3 (default) or 7. |
| `season_type` | string | No | Which chart: anime (default), chinese_anime, movie, documentary or tv. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_ranking",
  "count": 99,
  "platform": "bilibili",
  "results": [
    {
      "badge": "大会员",
      "copyright": "bilibili",
      "cover_url": "https://i0.hdslb.com/bfs/bangumi/image/38e2a273f528fd01c34f1fc4df0f69c64487efad.png",
      "danmaku_count": 23430580,
      "follower_count": 3022315,
      "horizontal_cover_url": "https://i0.hdslb.com/bfs/bangumi/image/6c108526eade13d04882b803f1d1e0dfe2a1886e.png",
      "is_vip_only": true,
      "latest_episode_label": "更新至第1285话",
      "platform": "bilibili",
      "rank": 1,
      "rating": 8.8,
      "rating_scale": 5,
      "season_id": "33415",
      "series_follower_count": 9444837,
      "title": "名侦探柯南（中配）",
      "url": "https://www.bilibili.com/bangumi/play/ss33415",
      "view_count": 2260740492
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of titles returned in the ranking list. |
| `results[].rank` | Numerical position of the title on the popularity chart. |
| `results[].title` | Name of the animated series, film, or show. |
| `results[].season_id` | Unique identifier for the season used to query detailed episode records. |
| `results[].view_count` | Total recorded views for the title. |
| `results[].danmaku_count` | Total number of timed comments submitted for the production. |
| `results[].follower_count` | Number of user accounts tracking or bookmarking this title. |
| `results[].rating` | Average user score, which is omitted if an inadequate number of reviews have been submitted. |
| `results[].latest_episode_label` | Text indicating the current release status or total episode count. |

### Notes

- The season_type parameter accepts anime (default), chinese_anime, movie, documentary, or tv.
- The days parameter only accepts 3 (default) or 7 as the calculation timeframe.
- Returns roughly 100 entries for anime and between 45 and 50 titles for other categories.
- The rating attribute is absent until a threshold of user evaluations is reached.

### Pricing

$0.0675 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-ranking.json`](../../../catalog/models/bilibili/bangumi-ranking.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-ranking
