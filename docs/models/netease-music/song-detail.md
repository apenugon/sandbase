# NetEase Cloud Music Song Details API: pricing, parameters and code examples

`netease-music/song-detail` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fsong-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get track metadata, album information, popularity metrics, and timestamped lyrics for a NetEase Cloud Music song ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsong-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsong-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/song-detail", "song_id": "186016"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/song-detail', {'song_id': '186016'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/song-detail", {
  "song_id": "186016"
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
	result, err := c.Run(ctx, "netease-music/song-detail", sandbase.Params{
		"song_id": "186016",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/song-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `song_id` | string | yes | NetEase Cloud Music song ID, such as 186016, or the song's link.  |

## Details

Retrieve detailed song information from NetEase Cloud Music by providing a track ID or song link. The endpoint returns artist names, album details, duration, VIP access status, and platform popularity scores. It also provides time-coded lyrics and their corresponding translations when available.

### Use cases

- Display synchronized lyrics and translations within third-party music players.
- Enrich music catalog records with artist credits, album names, and release dates.
- Check VIP subscription requirements and popularity scores for specific tracks.
- Retrieve album artwork URLs and duration metrics for audio library management.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/song-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"song_id": "186016"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `song_id` | string | Yes | NetEase Cloud Music song ID, such as 186016, or the song's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "song_detail",
  "platform": "netease_music",
  "results": {
    "album_id": "18905",
    "album_name": "叶惠美",
    "aliases": [
      "Sunny Day"
    ],
    "artist_ids": [
      "6452"
    ],
    "artists": [
      "周杰伦"
    ],
    "collected_at": "2026-12-27T09:04:59+00:00",
    "cover_url": "https://p2.music.126.net/ZGffiDQZrGj5s_hnR1CNbg==/109951165566379710.jpg",
    "duration_ms": 269000,
    "fee_code": 0,
    "id": "186016",
    "is_explicit": false,
    "is_vip": false,
    "lyrics": "[00:00.000] 作词 : 周杰伦\n[00:01.000] 作曲 : 周杰伦\n[00:02.000] 编曲 : 周杰伦\n[00:03.000] 制作人 : 周杰伦\n[00:04.000] 和声编写 : 周杰伦\n[00:05.000] 吉他 : 蔡科俊Again\n[00:06.000] 贝斯 : 陈任佑\n[0...",
    "lyrics_author": "意外的雪景",
    "platform": "netease_music",
    "popularity_score": 100,
    "published_at": "2003-07-30T16:00:00+00:00",
    "title": "晴天",
    "translated_lyrics": "[00:00.950]\n[00:01.950]\n[00:02.950]\n[00:03.950]\n[00:04.950]\n[00:05.950]\n[00:06.950]\n[00:07.950]\n[00:08.950]\n[00:28.950]\n[00:32.380]\n[00:35.870]\n[00:39.370]\n[...",
    "url": "https://music.163.com/#/song?id=186016"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the song on NetEase Cloud Music. |
| `results.title` | Title of the song. |
| `results.artists[]` | Names of the artists credited on the track. |
| `results.album_name` | Name of the album that contains the track. |
| `results.duration_ms` | Total duration of the audio track in milliseconds. |
| `results.popularity_score` | Platform heat rating indicating track popularity. |
| `results.is_vip` | Boolean indicating whether streaming the track requires a VIP membership. |
| `results.lyrics` | Original track lyrics with synchronized time codes. |
| `results.translated_lyrics` | Translated lyrics with synchronized time codes, if available. |
| `results.published_at` | Release timestamp of the track in ISO 8601 UTC format. |

### Notes

- The song_id parameter accepts either a numeric ID or a full track URL.
- Lyrics and translated lyrics retain standard LRC-style bracketed timestamps.
- Fields like translated_lyrics may contain empty timestamp blocks if no translation exists.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/song-detail.json`](../../../catalog/models/netease-music/song-detail.json) · Store page: https://www.sandbase.ai/model/netease-music/song-detail
