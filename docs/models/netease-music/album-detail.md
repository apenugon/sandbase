# NetEase Cloud Music Album Details API: pricing, parameters and code examples

`netease-music/album-detail` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Falbum-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata, track listings, artist details, and engagement metrics for a NetEase Cloud Music album using its album ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Falbum-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Falbum-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/album-detail", "album_id": "18905"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/album-detail', {'album_id': '18905'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/album-detail", {
  "album_id": "18905"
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
	result, err := c.Run(ctx, "netease-music/album-detail", sandbase.Params{
		"album_id": "18905",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/album-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `album_id` | string | yes | NetEase Cloud Music album ID, such as 18905, or the album's link.  |

## Details

This endpoint returns comprehensive album information from NetEase Cloud Music, including album title, release date, artist names, descriptions, and cover art URLs. It also outputs the tracklist alongside individual track durations, music video identifiers, and popularity scores. Users provide either an album ID or an album link to query the data.

### Use cases

- Extracting tracklists and track lengths to build music catalog databases.
- Analyzing popularity scores across tracks within a specific album.
- Gathering album metadata, such as release timestamps, artist identifiers, and cover images.
- Tracking user engagement metrics like comment counts and share volumes for specific albums.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/album-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"album_id": "18905"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `album_id` | string | Yes | NetEase Cloud Music album ID, such as 18905, or the album's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "album_detail",
  "platform": "netease_music",
  "results": {
    "album_type": "专辑",
    "aliases": [
      "Yeh Hui–mei"
    ],
    "artist_ids": [
      "6452"
    ],
    "artists": [
      "周杰伦"
    ],
    "collected_at": "2026-12-27T09:05:04+00:00",
    "comment_count": 5110,
    "cover_url": "https://p1.music.126.net/ZGffiDQZrGj5s_hnR1CNbg==/109951165566379710.jpg",
    "description": "2003年最被期待的专辑－周杰伦第四张全新国语大碟《叶惠美》，在万众期待之下，确定于7月31隆重发行。\n\n周杰伦2003年夏天全新大碟《叶惠美》即将全面曝光！ 久未露面的Jay，原来一直“闭关”筹备新碟，乘势于夏天再战乐坛。今次唱片会走复古而成熟的意大利风格，曲风再度跳脱以往自我风格；为了配合歌路和形象，Jay早...",
    "id": "18905",
    "platform": "netease_music",
    "published_at": "2003-07-30T16:00:00+00:00",
    "share_count": 2783,
    "sub_type": "录音室版",
    "title": "叶惠美",
    "track_count": 11,
    "tracks": [
      {
        "album_id": "18905",
        "album_name": "叶惠美",
        "aliases": [],
        "artist_ids": [
          "6452"
        ],
        "artists": [
          "周杰伦"
        ],
        "cover_url": "https://p2.music.126.net/ZGffiDQZrGj5s_hnR1CNbg==/109951165566379710.jpg",
        "duration_ms": 342000,
        "fee_code": 0,
        "id": "186014",
        "is_explicit": false,
        "is_vip": false,
        "mv_id": "154071",
        "popularity_score": 100,
        "rank": 1,
        "title": "以父之名",
        "url": "https://music.163.com/#/song?id=186014"
      }
    ],
    "url": "https://music.163.com/#/album?id=18905"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Title of the album. |
| `results.published_at` | Release timestamp of the album in ISO 8601 format. |
| `results.artists[]` | Names of the artists credited on the album. |
| `results.comment_count` | Total number of user comments on the album. |
| `results.track_count` | Total number of tracks included in the album. |
| `results.tracks[].id` | Unique identifier for the track. |
| `results.tracks[].title` | Title of the song. |
| `results.tracks[].duration_ms` | Track playback duration in milliseconds. |
| `results.tracks[].popularity_score` | Heat or popularity score of the track. |
| `results.tracks[].mv_id` | Identifier for the music video linked to the track, if present. |

### Notes

- The album_id parameter accepts either a numeric album identifier or a full NetEase Cloud Music album URL.
- Each item in the tracks array includes track-level metrics, duration, VIP flags, and artist IDs.
- Fields such as mv_id may be omitted from individual track objects if no associated music video exists.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/album-detail.json`](../../../catalog/models/netease-music/album-detail.json) · Store page: https://www.sandbase.ai/model/netease-music/album-detail
