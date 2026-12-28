# NetEase Cloud Music Playlist Tracks API: pricing, parameters and code examples

`netease-music/playlist` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fplaylist#inspect)

**Price:** $0.001–$0.005 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve tracks, rankings, and metadata from a NetEase Cloud Music playlist using its numeric ID or URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=20 | 0.001 |
| limit=100 | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fplaylist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fplaylist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/playlist", "playlist_id": "3778678"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/playlist', {'playlist_id': '3778678'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/playlist", {
  "playlist_id": "3778678"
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
	result, err := c.Run(ctx, "netease-music/playlist", sandbase.Params{
		"playlist_id": "3778678",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/playlist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `playlist_id` | string | yes | Specifies the NetEase Cloud Music playlist ID for the playlist action. Accepts either a numeric playlist ID or a URL containing playlist?id= or /playlist/ID. This parameter is distinct from song IDs and is not used by…  |

## Details

This endpoint returns the list of tracks contained within a NetEase Cloud Music playlist or chart, along with playlist-level statistics and individual track attributes. It accepts a playlist ID or web link, with optional pagination controls. Results include album details, artist identifiers, track durations, and popularity scores.

### Use cases

- Export track listings and metadata from top NetEase Cloud Music charts.
- Monitor playlist metrics including play counts and subscriber totals over time.
- Extract song URLs, album cover art, and artist IDs for music catalog matching.
- Track the ranking positions and popularity scores of trending tracks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/playlist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"playlist_id": "3778678"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `playlist_id` | string | Yes | Specifies the NetEase Cloud Music playlist ID for the playlist action. Accepts either a numeric playlist ID or a URL containing playlist?id= or /playlist/ID. This parameter is distinct from song IDs and is not used by the toplist action. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlist",
  "count": 20,
  "next_page_token": "pt1.iIdtBHNOtaZPpMqljkvC3mZL1Dmi8xtPunUOx8YeTa-_cavHeXRuzoxDaaAw3W5CN-Tnek4r0ZbDsSiexc2awhKOOAW7xHMRnPNysqm9CCtDSRXXSmrRHD0uCbSQNYxXAVqoHwdr9aPU2xkbHwRA5z3Wk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "album_cover_url": "https://p2.music.126.net/INQSTFWmsDYIQ7ldCT1HmQ==/109951174509404446.jpg",
      "album_id": "415077889",
      "album_name": "因为你还喜欢",
      "artist_ids": "34515052",
      "artists": "知晏",
      "duration_ms": 188823,
      "is_explicit": false,
      "platform": "netease_music",
      "playlist_cover_url": "https://p1.music.126.net/0SUEG8yDACfx0Bw2MYFv4Q==/109951170048519512.jpg",
      "playlist_id": "3778678",
      "playlist_name": "热歌榜",
      "playlist_play_count": 14314062848,
      "playlist_subscribed_count": 13292290,
      "playlist_track_count": 200,
      "playlist_type": "toplist",
      "playlist_updated_at": "2026-12-27T00:51:09+00:00",
      "popularity_score": 75,
      "published_at": "2026-12-22T16:00:00+00:00",
      "rank": 1,
      "snapshotted_at": "2026-12-27T09:04:57+00:00",
      "track_alias": "网易云音乐2026年度听歌报告主题曲",
      "track_id": "3472139655",
      "track_name": "因为你还喜欢",
      "track_url": "https://music.163.com/song?id=3472139655"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].playlist_name` | The title of the NetEase Cloud Music playlist. |
| `results[].playlist_play_count` | Total number of times the playlist has been played. |
| `results[].rank` | The numeric position of the track within the playlist or chart. |
| `results[].track_id` | The unique identifier for the song on NetEase Cloud Music. |
| `results[].track_name` | The title of the track. |
| `results[].artists` | Names of the artists associated with the track. |
| `results[].album_name` | The name of the album containing the track. |
| `results[].duration_ms` | The length of the track expressed in milliseconds. |
| `results[].popularity_score` | The popularity rating of the track on the platform. |
| `next_page_token` | Cursor string passed to retrieve the subsequent page of results. |

### Notes

- The playlist_id parameter accepts either a raw numeric ID or a full URL containing playlist?id= or /playlist/ID.
- The limit parameter controls the number of returned rows from 1 to 100, defaulting to 20.
- For pagination, pass the next_page_token value into page_token on subsequent calls with other parameters unchanged.
- Page tokens remain valid for 24 hours, and the final page omits the next_page_token field.

### Pricing

$0.001 per block of 20 rows: the default 20 rows cost $0.001, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/playlist.json`](../../../catalog/models/netease-music/playlist.json) · Store page: https://www.sandbase.ai/model/netease-music/playlist
