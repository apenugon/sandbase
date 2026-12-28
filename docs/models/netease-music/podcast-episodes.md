# NetEase Cloud Music Podcast Episodes API: pricing, parameters and code examples

`netease-music/podcast-episodes` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fpodcast-episodes#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List episodes for a specific NetEase Cloud Music podcast with duration, play counts, and engagement metrics using a podcast ID or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpodcast-episodes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpodcast-episodes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/podcast-episodes", "podcast_id": "792544462"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/podcast-episodes', {'podcast_id': '792544462'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/podcast-episodes", {
  "podcast_id": "792544462"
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
	result, err := c.Run(ctx, "netease-music/podcast-episodes", sandbase.Params{
		"podcast_id": "792544462",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/podcast-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: newest (default) or oldest first.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |
| `podcast_id` | string | yes | NetEase Cloud Music podcast ID, such as 792544462, or the podcast's link.  |

## Details

This endpoint returns episode records for a designated NetEase Cloud Music podcast, including audio duration, play counts, likes, and comments. It requires a podcast ID or URL and supports ordering by newest or oldest. Responses include up to 30 episodes per page with token-based pagination.

### Use cases

- Analyze listener engagement trends across episodes within a podcast channel.
- Archive episode metadata, audio durations, and episode numbers for cataloging.
- Track newly released episodes from selected podcasts over time.
- Identify top-performing episodes based on play counts and comment activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/podcast-episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"podcast_id": "792544462"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `podcast_id` | string | Yes | NetEase Cloud Music podcast ID, such as 792544462, or the podcast's link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: newest (default) or oldest first. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "podcast_episodes",
  "count": 30,
  "next_page_token": "pt1.CGAuI0LG0Dmt4XHXqzOiLSeeruNNYTydaiHQDENsy1iROjAcWzubiG79Xu_rw4RPLRS2EaR90Ou1etSVNRJD8N2xx-EW2Wmthdc3upeWavpxre60FB-3JNQ3oFEHU2CqNs3jxdtSG_203GfHTrjBs4f2n...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "category_name": "创作翻唱",
      "collected_at": "2026-12-27T09:05:28+00:00",
      "comment_count": 207,
      "cover_url": "https://p2.music.126.net/Dk8SWIUBmiiutKNK3rXRYw==/109951163773467863.jpg",
      "description": "河北师大附中\n乒乓少年背向我\n沉默的注视\n无法离开的教室",
      "duration_sec": "22",
      "duration_seconds": "22",
      "episode_number": 31,
      "id": "2066770638",
      "like_count": 1687,
      "platform": "netease_music",
      "play_count": 2796480,
      "podcast_id": "792544462",
      "podcast_title": "四只烤翅",
      "posted_at": "2020-04-21T15:20:17+00:00",
      "rank": 1,
      "share_count": 48,
      "title": "Ssi那个石家庄人（四合院版本）",
      "url": "https://music.163.com/#/program?id=2066770638"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier for the episode. |
| `results[].title` | The title of the episode. |
| `results[].duration_seconds` | The audio duration of the episode expressed in seconds. |
| `results[].play_count` | The total recorded play count for the episode. |
| `results[].like_count` | The total number of likes received by the episode. |
| `results[].comment_count` | The total number of comments submitted on the episode. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the episode became available. |
| `results[].url` | The web URL to access the episode on NetEase Cloud Music. |
| `next_page_token` | The pagination token required to fetch the next set of results. |
| `pagination.has_more` | Indicates whether additional pages of episodes are available. |

### Notes

- Provide either the numerical ID or the full web URL in the podcast_id parameter.
- Set sort to 'newest' (default) or 'oldest' to control the chronological ordering of results.
- Each page returns up to 30 episodes; supply next_page_token as page_token in the next request to advance.
- The final page leaves next_page_token absent and sets pagination.has_more to false.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/podcast-episodes.json`](../../../catalog/models/netease-music/podcast-episodes.json) · Store page: https://www.sandbase.ai/model/netease-music/podcast-episodes
