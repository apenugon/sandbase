# NetEase Cloud Music Podcast Episode Chart API: pricing, parameters and code examples

`netease-music/episode-ranking` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fepisode-ranking#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the top 100 podcast episodes on NetEase Cloud Music without requiring any query parameters. Returns chart positions, play counts, heat scores, and podcast details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fepisode-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fepisode-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/episode-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/episode-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/episode-ranking", {});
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
	result, err := c.Run(ctx, "netease-music/episode-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/episode-ranking` with the body above minus `model`.

## Details

This endpoint provides the top 100 trending podcast episodes on NetEase Cloud Music. Each record includes current and previous rank, play counts, heat scores, durations, and category names. The endpoint requires no request parameters.

### Use cases

- Track trending podcast episodes across NetEase Cloud Music.
- Monitor chart movement and heat score shifts over time.
- Identify top-performing podcast categories and creators.
- Aggregate listener engagement metrics such as plays, likes, and comments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/episode-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "episode_ranking",
  "count": 100,
  "platform": "netease_music",
  "results": [
    {
      "category_name": "脱口秀",
      "collected_at": "2026-12-27T09:05:32+00:00",
      "comment_count": 211,
      "cover_url": "https://p2.music.126.net/i8hQLKfDwMmLo_jCfC0ZHA==/109951174237669940.jpg",
      "description": "关于爱情，我终于想明白了几件事爱情可以被解释，但永远无法被解释完。\n经历过一些感情以后，我依然说不清爱情到底是什么。但关于独立、空间、付出、沟通、吸引力，以及如何面对外界的意见，有6件事情我终于比以前明白了一点。\n这期视频不是教大家怎么谈恋爱，只是想分享这些年我在感情里的一些经历和思考。\n也许爱情本来就不是拿来搞...",
      "duration_sec": "2190",
      "duration_seconds": "2190",
      "episode_number": 1,
      "heat_score": 23459,
      "id": "3732123157",
      "like_count": 6764,
      "platform": "netease_music",
      "play_count": 1712754,
      "podcast_id": "1501632984",
      "podcast_title": "大麦哥",
      "posted_at": "2026-11-06T11:36:24+00:00",
      "previous_rank": 12,
      "rank": 7,
      "share_count": 303,
      "title": "大麦哥—爱情",
      "url": "https://music.163.com/#/program?id=3732123157"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of ranked episodes returned in the response. |
| `results[].rank` | Current position of the episode on the chart. |
| `results[].previous_rank` | Previous position of the episode on the chart. |
| `results[].title` | Title of the podcast episode. |
| `results[].podcast_title` | Name of the parent podcast channel. |
| `results[].heat_score` | Platform popularity metric calculated for the episode. |
| `results[].play_count` | Total recorded listens for the episode. |
| `results[].duration_seconds` | Length of the audio track formatted as a string in seconds. |
| `results[].category_name` | Genre or topic tag assigned to the episode. |

### Notes

- No request parameters or request body fields are required.
- The response provides a fixed list of 100 entries without pagination support.
- The previous rank field can be absent if the episode recently entered the chart.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/episode-ranking.json`](../../../catalog/models/netease-music/episode-ranking.json) · Store page: https://www.sandbase.ai/model/netease-music/episode-ranking
