# NetEase Cloud Music Podcast Rankings API: pricing, parameters and code examples

`netease-music/podcast-ranking` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fpodcast-ranking#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the rising or most popular podcast charts from NetEase Cloud Music with heat scores and ranking history.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpodcast-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpodcast-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/podcast-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/podcast-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/podcast-ranking", {});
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
	result, err := c.Run(ctx, "netease-music/podcast-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/podcast-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `list_type` | string |  | Which chart: rising (default) or popular.  |

## Details

This endpoint returns podcast leaderboard rankings from NetEase Cloud Music for up to 100 entries. It accepts a parameter to select between the rising chart and the popular chart. Each entry includes performance statistics such as play count, bookmark count, category information, and rank changes.

### Use cases

- Track ranking shifts and momentum for trending audio programs over time.
- Analyze top-performing podcast categories and audience engagement levels.
- Benchmark host performance by comparing play counts and subscriber bookmarks.
- Display podcast leaderboards inside external audio curation dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/podcast-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `list_type` | string | No | Which chart: rising (default) or popular. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "podcast_ranking",
  "count": 64,
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 455486,
      "category_id": "2001",
      "category_name": "创作翻唱",
      "collected_at": "2026-12-27T09:05:30+00:00",
      "cover_url": "https://p1.music.126.net/iRkVEquf5YAkzIILGyM_lg==/109951163905919405.jpg",
      "created_at": "2019-03-05T11:39:27+00:00",
      "creator_id": "454519979",
      "creator_name": "一条小团团OvO",
      "description": "可神经可温柔的宝藏女声",
      "episode_count": 56,
      "heat_score": 116563,
      "id": "792868378",
      "is_paid": false,
      "platform": "netease_music",
      "play_count": 131883612,
      "previous_rank": 3,
      "rank": 1,
      "title": "一条小团团OvO的翻唱合集",
      "url": "https://music.163.com/#/djradio?id=792868378"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of podcast records returned in the response list. |
| `results[].rank` | The current position of the podcast on the chart. |
| `results[].previous_rank` | The position of the podcast on the preceding chart calculation. |
| `results[].heat_score` | The platform popularity metric calculated for the podcast. |
| `results[].title` | The name of the podcast. |
| `results[].creator_name` | The display name of the podcast host or producer. |
| `results[].play_count` | The total number of audio plays accumulated by the podcast. |
| `results[].bookmark_count` | The number of users who saved or favorited the podcast. |
| `results[].episode_count` | The total number of episodes released under the podcast. |

### Notes

- The list_type parameter accepts either rising or popular.
- Leaving list_type empty defaults to the rising chart.
- The chart returns up to 100 items per response.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/podcast-ranking.json`](../../../catalog/models/netease-music/podcast-ranking.json) · Store page: https://www.sandbase.ai/model/netease-music/podcast-ranking
