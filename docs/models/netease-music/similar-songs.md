# NetEase Cloud Music Similar Songs API: pricing, parameters and code examples

`netease-music/similar-songs` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fsimilar-songs#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recommended similar tracks for a given NetEase Cloud Music song ID or song URL. Returns track metadata including title, artist names, album info, and popularity score.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsimilar-songs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsimilar-songs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/similar-songs", "song_id": "347230"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/similar-songs', {'song_id': '347230'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/similar-songs", {
  "song_id": "347230"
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
	result, err := c.Run(ctx, "netease-music/similar-songs", sandbase.Params{
		"song_id": "347230",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/similar-songs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `song_id` | string | yes | NetEase Cloud Music song ID, such as 186016, or the song's link.  |

## Details

This endpoint returns song recommendations associated with a specified NetEase Cloud Music track. It requires a valid song ID or link and returns up to five recommended songs with artist, album, and playback metadata. An optional limit parameter can restrict the number of items returned.

### Use cases

- Building automated playback queues based on the currently playing track.
- Displaying related track recommendations on music detail pages.
- Exploring musical connections and artist overlaps across related songs.
- Powering personalized discovery feeds in third-party media players.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/similar-songs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"song_id": "347230"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `song_id` | string | Yes | NetEase Cloud Music song ID, such as 186016, or the song's link. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "similar_songs",
  "count": 5,
  "platform": "netease_music",
  "results": [
    {
      "album_id": "19209",
      "album_name": "Merry Christmas I Love You",
      "aliases": [],
      "artist_ids": [
        "6460"
      ],
      "artists": [
        "张学友"
      ],
      "collected_at": "2026-12-27T09:05:01+00:00",
      "cover_url": "https://p2.music.126.net/81gu1_frstdo21eFUPYwSQ==/27487790706423.jpg",
      "duration_ms": 264405,
      "fee_code": 8,
      "id": "190112",
      "is_explicit": false,
      "is_vip": false,
      "platform": "netease_music",
      "popularity_score": 100,
      "rank": 1,
      "title": "Merry Christmas I Love You (Christmas Version)",
      "url": "https://music.163.com/#/song?id=190112"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of similar songs returned in the response. |
| `results[].id` | The unique NetEase Cloud Music identifier for the recommended song. |
| `results[].title` | The title of the recommended track. |
| `results[].artists` | The names of the artists credited on the track. |
| `results[].album_name` | The name of the album containing the track. |
| `results[].duration_ms` | The total playback length of the track in milliseconds. |
| `results[].popularity_score` | The platform popularity or heat score assigned to the track. |
| `results[].rank` | The position of the track within the recommendation results. |

### Notes

- Accepts either a raw numeric song ID or a complete NetEase Cloud Music track link.
- The platform returns at most 5 recommendations per song.
- Some tracks return an empty results list if no recommendations exist.
- Setting the limit parameter truncates the results list and does not fetch additional items.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/similar-songs.json`](../../../catalog/models/netease-music/similar-songs.json) · Store page: https://www.sandbase.ai/model/netease-music/similar-songs
