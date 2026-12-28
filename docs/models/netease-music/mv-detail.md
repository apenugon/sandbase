# NetEase Cloud Music Video Details API: pricing, parameters and code examples

`netease-music/mv-detail` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fmv-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata, performance metrics, and artist information for a specific NetEase Cloud Music video using its identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fmv-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fmv-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/mv-detail", "mv_id": "10847768"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/mv-detail', {'mv_id': '10847768'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/mv-detail", {
  "mv_id": "10847768"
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
	result, err := c.Run(ctx, "netease-music/mv-detail", sandbase.Params{
		"mv_id": "10847768",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/mv-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mv_id` | string | yes | NetEase Cloud Music music video ID, such as 10847768, or the video's link.  |

## Details

This endpoint returns details for a single NetEase Cloud Music video, including artist names, playback duration, and cover art. It also supplies engagement metrics such as play counts, likes, comments, and shares. A valid music video ID or video link is required as input.

### Use cases

- Track view counts and likes to evaluate music video popularity.
- Extract comment and share totals to analyze audience engagement trends.
- Enrich media catalogs with video runtimes and cover image URLs.
- Identify associated artist records using the linked artist identifier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/mv-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mv_id": "10847768"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mv_id` | string | Yes | NetEase Cloud Music music video ID, such as 10847768, or the video's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "mv_detail",
  "platform": "netease_music",
  "results": {
    "artist_id": "12367021",
    "artist_name": "AlimjanHasan",
    "collected_at": "2026-12-27T09:05:25+00:00",
    "comment_count": 143,
    "cover_url": "https://p1.music.126.net/GitdSg4rKvb5pypkwt5NuA==/109951163818515352.jpg",
    "duration_sec": "315",
    "duration_seconds": "315",
    "id": "10847768",
    "like_count": 8210,
    "platform": "netease_music",
    "play_count": 1034593,
    "published_at": "2019-01-26T00:00:00+00:00",
    "qualities": [],
    "share_count": 11211,
    "title": "ixanmas Boldum",
    "url": "https://music.163.com/#/mv?id=10847768"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier for the music video. |
| `results.title` | Title of the music video. |
| `results.artist_name` | Name of the performing artist. |
| `results.artist_id` | Platform identifier for the performing artist. |
| `results.duration_seconds` | Total runtime of the video in seconds. |
| `results.play_count` | Total number of video views recorded. |
| `results.like_count` | Total number of likes given to the video. |
| `results.comment_count` | Total count of user comments on the video. |
| `results.share_count` | Total number of times users shared the video. |
| `results.published_at` | Timestamp indicating when the video was released. |

### Notes

- The mv_id parameter accepts either a numeric video identifier or a full NetEase Cloud Music video URL.
- Duration values are provided as string-formatted integers representing seconds.
- Available resolution formats appear within the qualities array when supported.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/mv-detail.json`](../../../catalog/models/netease-music/mv-detail.json) · Store page: https://www.sandbase.ai/model/netease-music/mv-detail
