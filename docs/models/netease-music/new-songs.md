# NetEase Cloud Music New Songs API: pricing, parameters and code examples

`netease-music/new-songs` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fnew-songs#inspect)

**Price:** $0.019022 per run in this example (actual price may vary) · **Modes:** sync

List the 100 newest featured tracks on NetEase Cloud Music filtered by geographic area. Each entry includes track names, artist details, album metadata, and chart rankings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019022 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019022)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fnew-songs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fnew-songs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/new-songs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/new-songs', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/new-songs", {});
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
	result, err := c.Run(ctx, "netease-music/new-songs", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/new-songs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area` | string |  | Music from: all (default), chinese, western, japanese or korean.  |

## Details

This endpoint retrieves the top 100 new songs featured on NetEase Cloud Music. Results can cover all music or focus on regions such as Chinese, Western, Japanese, or Korean releases. Each record contains song IDs, artist names, album titles, cover images, and playback durations.

### Use cases

- Track newly released songs across specific regional music markets.
- Populate discovery feeds with the latest trending releases.
- Monitor chart positions and popularity metrics for target artists.
- Build automated playlists based on recent music additions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/new-songs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area` | string | No | Music from: all (default), chinese, western, japanese or korean. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "new_songs",
  "count": 100,
  "platform": "netease_music",
  "results": [
    {
      "album_id": "616904961",
      "album_name": "女也 2",
      "aliases": [],
      "artist_ids": [
        "10204"
      ],
      "artists": [
        "杨千嬅"
      ],
      "collected_at": "2026-12-27T09:05:20+00:00",
      "cover_url": "https://p1.music.126.net/8fSDd9ELFLGj9B8bvDJPgQ==/109951174502381080.jpg",
      "duration_ms": 278133,
      "fee_code": 8,
      "id": "3676213486",
      "is_vip": false,
      "platform": "netease_music",
      "popularity_score": 100,
      "rank": 1,
      "title": "纯真",
      "url": "https://music.163.com/#/song?id=3676213486"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the song. |
| `results[].title` | Title of the song. |
| `results[].rank` | Current position of the song in the new releases list. |
| `results[].artists[]` | Names of the artists credited on the track. |
| `results[].album_name` | Title of the album that features the track. |
| `results[].duration_ms` | Length of the track in milliseconds. |
| `results[].popularity_score` | Relative popularity metric assigned by the platform. |
| `results[].cover_url` | Direct link to the album artwork image. |

### Notes

- The area parameter accepts all, chinese, western, japanese, or korean.
- Omitting the area parameter defaults to retrieving songs from all regions.
- Responses return a maximum fixed count of 100 tracks.

### Pricing

$0.019022 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/new-songs.json`](../../../catalog/models/netease-music/new-songs.json) · Store page: https://www.sandbase.ai/model/netease-music/new-songs
