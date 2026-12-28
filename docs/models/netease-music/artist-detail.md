# NetEase Cloud Music Artist Profile API: pricing, parameters and code examples

`netease-music/artist-detail` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fartist-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get profile information and top popular songs for a NetEase Cloud Music artist using their artist ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/artist-detail", "artist_id": "6452"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/artist-detail', {'artist_id': '6452'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/artist-detail", {
  "artist_id": "6452"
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
	result, err := c.Run(ctx, "netease-music/artist-detail", sandbase.Params{
		"artist_id": "6452",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/artist-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `artist_id` | string | yes | NetEase Cloud Music artist ID, such as 6452, or the artist's link.  |

## Details

This endpoint returns detailed information for a specific artist on NetEase Cloud Music, including biographical data, profile images, discography totals, and up to 50 top tracks. It requires an artist identifier or a profile link as input.

### Use cases

- Displaying artist overview details including biography, aliases, and profile images.
- Auditing discography size by checking total album, song, and music video counts.
- Fetching an artist's most popular tracks along with duration and popularity scores.
- Cross-referencing music catalog data using track IDs and album IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/artist-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "6452"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | Yes | NetEase Cloud Music artist ID, such as 6452, or the artist's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_detail",
  "platform": "netease_music",
  "results": {
    "album_count": 49,
    "aliases": [
      "Jay Chou"
    ],
    "avatar_url": "https://p1.music.126.net/NWv6PtSBkyWZzqbJVzBr7g==/109951169164936450.jpg",
    "bio": "周杰伦（Jay Chou），1979年1月18日出生于台湾省新北市，祖籍福建省永春县，华语流行乐男歌手、音乐人、演员、导演，毕业于淡江中学 。\n2000年，发行个人首张音乐专辑《Jay》 ，并在华语乐坛获得广泛关注 。2001年，凭借音乐专辑《范特西》奠定其在乐坛的地位 ，并获得三座台湾金曲奖 [38]。2003...",
    "collected_at": "2026-12-27T09:05:08+00:00",
    "display_name": "周杰伦",
    "hot_songs": [
      {
        "album_id": "21349",
        "album_name": "看我72变",
        "aliases": [
          "单元剧《上班女郎》主题曲"
        ],
        "artist_ids": [
          "7219"
        ],
        "artists": [
          "蔡依林"
        ],
        "cover_url": "https://p1.music.126.net/8D2Pd7EuvGboMyE2xWc47A==/109951172453712025.jpg",
        "duration_ms": 294600,
        "fee_code": 1,
        "id": "210049",
        "is_explicit": false,
        "is_vip": true,
        "popularity_score": 100,
        "title": "布拉格广场",
        "url": "https://music.163.com/#/song?id=210049"
      }
    ],
    "id": "6452",
    "mv_count": 9,
    "platform": "netease_music",
    "song_count": 591,
    "url": "https://music.163.com/#/artist?id=6452"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.display_name` | The primary name of the artist. |
| `results.aliases[]` | Alternative names or stage names for the artist. |
| `results.bio` | Biographical summary of the artist. |
| `results.song_count` | Total number of songs cataloged under the artist. |
| `results.album_count` | Total number of albums cataloged under the artist. |
| `results.mv_count` | Total number of music videos cataloged under the artist. |
| `results.hot_songs[].title` | Name of the track. |
| `results.hot_songs[].popularity_score` | Relative popularity score of the track on the platform. |
| `results.hot_songs[].duration_ms` | Track length measured in milliseconds. |

### Notes

- The artist_id parameter accepts either a raw numeric ID or a full NetEase Cloud Music profile URL.
- The hot_songs list contains up to 50 of the artist's most popular tracks.
- Tracks list collaborative musicians and their IDs in the artists and artist_ids arrays.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/artist-detail.json`](../../../catalog/models/netease-music/artist-detail.json) · Store page: https://www.sandbase.ai/model/netease-music/artist-detail
