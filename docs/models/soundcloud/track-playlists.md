# SoundCloud Playlists Containing a Track API: pricing, parameters and code examples

`soundcloud/track-playlists` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Ftrack-playlists#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List public SoundCloud playlists that include a specific track ID. Returns playlist metadata, track counts, and creator details across paginated results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ftrack-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ftrack-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/track-playlists", "track_id": "1785749355"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/track-playlists', {'track_id': '1785749355'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/track-playlists", {
  "track_id": "1785749355"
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
	result, err := c.Run(ctx, "soundcloud/track-playlists", sandbase.Params{
		"track_id": "1785749355",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/track-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `track_id` | string | yes | The track's numeric ID, the id on search, artist_tracks or tag rows.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns public playlists containing a designated SoundCloud track, excluding full albums. It requires a numeric track identifier and supports pagination via tokens. Each response delivers up to 20 playlists alongside engagement metrics and curator profiles.

### Use cases

- Track which user playlists feature a newly released song.
- Discover influential curators who include specific tracks in their mixes.
- Analyze playlist co-occurrences and genres associated with a given audio track.
- Monitor organic playlist placements and reach across community collections.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/track-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"track_id": "1785749355"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `track_id` | string | Yes | The track's numeric ID, the id on search, artist_tracks or tag rows. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "track_playlists",
  "count": 20,
  "next_page_token": "pt1.gP87viL5MpXDagbF0_MKmPjfWd5iQIbowPuX_PdINrquSzHy0EXFgBtBXouBqqPqCcGK768bu1un0k-w_-50qfT_BohjTjW_rEsbIZvYRggpVwr1wegPufdquwj7Pumo4IUv-yfu7JLhTubrZttsZsXhv...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_id": "4269948",
      "artist_name": "LUK",
      "artist_url": "https://soundcloud.com/luk_music",
      "artist_verified": true,
      "artwork_url": "https://i1.sndcdn.com/artworks-bobz7bw7tO7nEFtb-bi8rlg-large.jpg",
      "duration_sec": 50145,
      "duration_seconds": 50145,
      "genre": "ibiza 2026",
      "id": "1522176679",
      "is_album": false,
      "like_count": 69259,
      "platform": "soundcloud",
      "posted_at": "2022-11-04T13:02:55+00:00",
      "repost_count": 2281,
      "text": "Summer 2026 Techno Remix  Dance cover songs summer hits summer ibiza grand theft auto summer Songs Best ibiza 2026 Afro top mix tech house Charts>> linksr.io...",
      "title": "Ibiza summer Techno Remix House 2026 Afro House Top Deep Mix Holiday🌴GTA6 Lounge Songs Chill Sunset",
      "track_count": 183,
      "url": "https://soundcloud.com/luk_music/sets/ibiza-techno-afro-house-remixes-2026-summer-mix"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination token required to retrieve the subsequent page of playlists. |
| `pagination.has_more` | A boolean indicating whether additional pages of playlist results are available. |
| `results[].id` | The unique identifier of the playlist containing the track. |
| `results[].title` | The title of the playlist. |
| `results[].artist_name` | The display name of the user who compiled the playlist. |
| `results[].like_count` | The total number of likes received by the playlist. |
| `results[].track_count` | The total number of tracks included in the playlist. |
| `results[].duration_seconds` | The total playback length of the playlist in seconds. |

### Notes

- Supply track_id as a string containing the numeric track ID.
- Pass next_page_token into page_token to retrieve subsequent pages.
- Each request returns up to 20 playlists, excluding albums.
- The next_page_token property is absent on the final page of results.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/track-playlists.json`](../../../catalog/models/soundcloud/track-playlists.json) · Store page: https://www.sandbase.ai/model/soundcloud/track-playlists
