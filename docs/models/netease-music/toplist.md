# NetEase Cloud Music Charts API: pricing, parameters and code examples

`netease-music/toplist` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Ftoplist#inspect)

**Price:** $0.001–$0.005 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve current music chart rankings, track metadata, and playlist performance metrics from NetEase Cloud Music using optional pagination parameters.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=20 | 0.001 |
| limit=100 | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftoplist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Ftoplist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/toplist"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/toplist', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/toplist", {});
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
	result, err := c.Run(ctx, "netease-music/toplist", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/toplist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint provides rankings from NetEase Cloud Music charts, including track titles, artist details, album information, and chart positions. Users can paginate through the leaderboard records by passing an optional page token and specifying the number of items per request.

### Use cases

- Monitor trending tracks and artist popularity across NetEase music charts.
- Track chart position changes and streaming metrics for catalog songs over time.
- Sync official music chart metadata and album artwork into internal music databases.
- Analyze listening trends and hit records in the Chinese streaming market.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/toplist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "toplist",
  "count": 20,
  "next_page_token": "pt1.k9XS-Ke2b0eb49MEK7cQvqJs6VELgHHJEeNfxEfDDx-r6GTwUccb6vcdEPgpkj3zpnnx9UuHCEzCYldThtcOlAwSLs-5uKseYbDNUKdPtq2Wrh0tu8xeM5PLHjYsyvsjv2fMwTvF4qdl_RiR2RuUTj8lZ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "album_cover_url": "https://p1.music.126.net/INQSTFWmsDYIQ7ldCT1HmQ==/109951174509404446.jpg",
      "album_id": "415077889",
      "album_name": "因为你还喜欢",
      "artist_ids": "34515052",
      "artists": "知晏",
      "duration_ms": 188823,
      "is_explicit": false,
      "platform": "netease_music",
      "playlist_cover_url": "https://p1.music.126.net/5guhqPBTcIrrhLBotgaT6w==/109951170048511751.jpg",
      "playlist_id": "3779629",
      "playlist_name": "新歌榜",
      "playlist_play_count": 3235900416,
      "playlist_subscribed_count": 2825059,
      "playlist_track_count": 100,
      "playlist_type": "toplist",
      "playlist_updated_at": "2026-12-27T05:46:55+00:00",
      "popularity_score": 75,
      "published_at": "2026-12-22T16:00:00+00:00",
      "rank": 1,
      "snapshotted_at": "2026-12-27T09:04:55+00:00",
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
| `results[].rank` | The current position of the track on the chart. |
| `results[].track_name` | The title of the ranked song. |
| `results[].track_id` | The unique identifier for the track on NetEase Cloud Music. |
| `results[].artists` | The names of the performing artists, separated by pipes for multiple contributors. |
| `results[].album_name` | The title of the album containing the track. |
| `results[].playlist_name` | The name of the chart playlist. |
| `results[].popularity_score` | The calculated popularity metric for the song on the platform. |
| `results[].duration_ms` | The track length expressed in milliseconds. |
| `next_page_token` | A pagination token passed into subsequent requests to access the next page of results. |

### Notes

- The limit parameter controls row count between 1 and 100, defaulting to 20.
- To retrieve the next set of items, pass the next_page_token from the previous response into page_token without changing other parameters.
- Each page token remains valid for 24 hours, and the final page omits next_page_token.

### Pricing

$0.001 per block of 20 rows: the default 20 rows cost $0.001, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/toplist.json`](../../../catalog/models/netease-music/toplist.json) · Store page: https://www.sandbase.ai/model/netease-music/toplist
