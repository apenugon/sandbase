# Spotify Playlist Tracks and Details API: pricing, parameters and code examples

`spotify/playlist` · data API · Spotify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/spotify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=spotify%2Fplaylist#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve metadata and track listings for a Spotify playlist using its URL, URI, or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fplaylist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fplaylist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/playlist", "url": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('spotify/playlist', {'url': 'https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("spotify/playlist", {
  "url": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"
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
	result, err := c.Run(ctx, "spotify/playlist", sandbase.Params{
		"url": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/spotify/playlist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target open.spotify.com link, spotify:type:ID URI, or raw entity ID corresponding to the chosen action (artist, track, album, or playlist). Input types must match the endpoint action and cannot be…  |

## Details

This endpoint returns playlist details including follower count, title, cover image, and owner information along with its list of tracks. Each track record includes stream counts, artist credits, duration, and album information. A single playlist link, URI, or ID is required as input.

### Use cases

- Monitor track placements and changes within curated streaming compilations.
- Track playlist follower growth and audience engagement over time.
- Extract stream counts and metadata for songs appearing on popular charts.
- Synchronize external music catalog databases with public playlist tracklists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/spotify/playlist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target open.spotify.com link, spotify:type:ID URI, or raw entity ID corresponding to the chosen action (artist, track, album, or playlist). Input types must match the endpoint action and cannot be interchanged. Legacy profile endpoints accept full Spotify links to return album and single streaming metadata rather than user profile account details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlist",
  "platform": "spotify",
  "results": {
    "follower_count": 33369142,
    "id": "37i9dQZF1DXcBWIGoYBM5M",
    "image_url": "https://i.scdn.co/image/ab67706f000000029b225159885d147e0f77859c",
    "name": "Today’s Top Hits",
    "owner_name": "Spotify",
    "platform": "spotify",
    "text": "The hottest 50. Cover: Karol G",
    "track_count": 50,
    "tracks": [
      {
        "added_at": "2026-11-06T05:02:41+00:00",
        "album_name": "NO ME ARREPIENTO DE SENTIR TANTO",
        "artists": [
          "KAROL G"
        ],
        "disc_number": 1,
        "duration_ms": 226000,
        "id": "3h5T5JypYU7huFiVYhv1dr",
        "image_url": "https://i.scdn.co/image/ab67616d0000b27321deb742375f88edfb2e7368",
        "is_explicit": false,
        "name": "BbY WOW",
        "platform": "spotify",
        "play_count": 656678137,
        "release_date": "2026-08-07",
        "track_number": 11,
        "url": "https://open.spotify.com/track/3h5T5JypYU7huFiVYhv1dr"
      }
    ],
    "url": "https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Title of the playlist. |
| `results.follower_count` | Total number of users following the playlist. |
| `results.owner_name` | Display name of the entity that manages the playlist. |
| `results.track_count` | Total number of tracks included in the playlist. |
| `results.tracks[].name` | Title of the individual track. |
| `results.tracks[].artists` | List of artist names credited on the track. |
| `results.tracks[].play_count` | Total stream count recorded for the track. |
| `results.tracks[].duration_ms` | Length of the track in milliseconds, which may be rounded to whole seconds. |
| `results.tracks[].added_at` | ISO 8601 timestamp indicating when the track was added to the playlist. |

### Notes

- Accepts open.spotify.com playlist links, spotify:playlist:ID URIs, or raw entity IDs.
- Track duration_ms values may be rounded to whole seconds.
- Optional metrics such as save_count may be omitted from the output.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/spotify/playlist.json`](../../../catalog/models/spotify/playlist.json) · Store page: https://www.sandbase.ai/model/spotify/playlist
