# NetEase Cloud Music Artist Songs API: pricing, parameters and code examples

`netease-music/artist-songs` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fartist-songs#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List songs by a NetEase Cloud Music artist ordered by popularity or release time using an artist ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-songs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fartist-songs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/artist-songs", "artist_id": "6452"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/artist-songs', {'artist_id': '6452'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/artist-songs", {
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
	result, err := c.Run(ctx, "netease-music/artist-songs", sandbase.Params{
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

Same call via the path form: `POST /v1/api/netease-music/artist-songs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: hot (default, most popular first) or time (newest first).  |
| `artist_id` | string | yes | NetEase Cloud Music artist ID, such as 6452, or the artist's link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns a paginated list of tracks released by a specified NetEase Cloud Music artist. Users provide an artist ID or URL, with an optional sorting preference for top tracks or newest releases. Each response includes song identifiers, titles, album information, duration, and collaborator details.

### Use cases

- Monitor catalog releases and track discography updates for specific artists.
- Map collaborator networks and feature credits across an artist's songs.
- Compile popularity metrics and duration data across an artist's complete tracklist.
- Identify VIP-required or explicit tracks within a creator's catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/artist-songs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "6452"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | Yes | NetEase Cloud Music artist ID, such as 6452, or the artist's link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: hot (default, most popular first) or time (newest first). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_songs",
  "count": 50,
  "next_page_token": "pt1.7hvhDN5OnaIQMEp6KrKsshqI6fhGHnicYuSPCsPXiRjw93qAPVRSSM6dPj8FgjEf83uKAyawEMpMuLQKtRSLBEkpXmn5q0LerYObskUmqc3wVJ25NMMt_lLPErkIhpR2leOZPcl8bKtcHe3wO0mxO__T5...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "album_id": "29597",
      "album_name": "有点野",
      "aliases": [],
      "artist_ids": [
        "9612"
      ],
      "artists": [
        "温岚"
      ],
      "collected_at": "2026-12-27T09:05:10+00:00",
      "cover_url": "https://p1.music.126.net/t1KaAJmIphZKdPq8JfItbA==/109951170514287417.jpg",
      "duration_ms": 319039,
      "fee_code": 0,
      "id": "298317",
      "is_explicit": false,
      "is_vip": false,
      "platform": "netease_music",
      "popularity_score": 100,
      "rank": 1,
      "title": "屋顶",
      "url": "https://music.163.com/#/song?id=298317"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numerical identifier for the song. |
| `results[].title` | Title of the song. |
| `results[].album_id` | Identifier of the album containing the track. |
| `results[].album_name` | Name of the album containing the track. |
| `results[].artists[]` | Names of all credited artists on the track. |
| `results[].duration_ms` | Track playback length in milliseconds. |
| `results[].popularity_score` | Platform popularity rating for the song. |
| `results[].is_vip` | Indicates whether playback requires a VIP subscription. |
| `next_page_token` | Cursor token to supply as page_token for retrieving the next set of results. |
| `pagination.has_more` | Boolean flag indicating if additional pages of tracks exist. |

### Notes

- The artist_id parameter accepts either a raw numeric ID or a full artist profile link.
- Results return up to 50 tracks per call.
- Set the sort parameter to hot for popularity order or time for newest tracks first.
- Omit page_token on the initial request, then pass back next_page_token to fetch subsequent pages.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/artist-songs.json`](../../../catalog/models/netease-music/artist-songs.json) · Store page: https://www.sandbase.ai/model/netease-music/artist-songs
