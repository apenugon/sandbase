# SoundCloud Playlist Details API: pricing, parameters and code examples

`soundcloud/playlist` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fplaylist#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, track counts, and engagement statistics for a SoundCloud playlist using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fplaylist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fplaylist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/playlist", "url": "https://soundcloud.com/edsheeran/sets/drunk-remixes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/playlist', {'url': 'https://soundcloud.com/edsheeran/sets/drunk-remixes'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/playlist", {
  "url": "https://soundcloud.com/edsheeran/sets/drunk-remixes"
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
	result, err := c.Run(ctx, "soundcloud/playlist", sandbase.Params{
		"url": "https://soundcloud.com/edsheeran/sets/drunk-remixes",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/playlist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target SoundCloud resource link. Use direct track URLs for track, artist profile links for artist (which parse down to the creator path), and complete /sets/ URLs for playlist. Non-playlist links provided…  |
| `query` | string |  | Provides a secondary fallback search term for the playlist action that takes lower precedence than keyword. Supplying this parameter does not drop the requirement to pass url.  |
| `keyword` | string |  | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist…  |

## Details

This endpoint returns playlist information including creator details, duration, track counts, and engagement metrics. It requires a direct SoundCloud playlist link containing the /sets/ path. If a direct set URL is not provided, optional search terms serve as a fallback.

### Use cases

- Retrieve total track counts and run times for specific music sets.
- Monitor engagement statistics such as like and repost counts on curated playlists.
- Verify artist profile links and verification badges associated with an album or compilation.
- Archive playlist descriptions and release timestamps for music cataloging.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/playlist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/edsheeran/sets/drunk-remixes"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target SoundCloud resource link. Use direct track URLs for track, artist profile links for artist (which parse down to the creator path), and complete /sets/ URLs for playlist. Non-playlist links provided to the playlist action trigger a general search fallback and may not return the specific target entity. |
| `keyword` | string | No | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist action, this parameter serves as a fallback search term only when a full /sets/ URL is missing, which does not guarantee an exact playlist match. |
| `query` | string | No | Provides a secondary fallback search term for the playlist action that takes lower precedence than keyword. Supplying this parameter does not drop the requirement to pass url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlist",
  "platform": "soundcloud",
  "results": {
    "artist_name": "Ed Sheeran",
    "artist_url": "https://soundcloud.com/edsheeran",
    "artist_verified": true,
    "artwork_url": "https://i1.sndcdn.com/artworks-000017975516-f05red-large.jpg",
    "duration_sec": 1538,
    "duration_seconds": 1538,
    "id": "1512649",
    "is_album": false,
    "like_count": 2292,
    "platform": "soundcloud",
    "posted_at": "2012-01-17T13:32:33+00:00",
    "repost_count": 467,
    "text": "Pre-order this set on iTunes: http://bit.ly/xjLkfx",
    "title": "Drunk Remixes",
    "track_count": 5,
    "url": "https://soundcloud.com/edsheeran/sets/drunk-remixes"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier for the playlist. |
| `results.title` | Title of the playlist. |
| `results.artist_name` | Display name of the artist or profile who uploaded the playlist. |
| `results.artist_verified` | Boolean flag indicating whether the artist profile is verified. |
| `results.track_count` | Total number of tracks included in the playlist. |
| `results.duration_sec` | Total playback time of all tracks combined, measured in seconds. |
| `results.like_count` | Total count of likes the playlist has accumulated. |
| `results.repost_count` | Total count of reposts the playlist has received. |
| `results.posted_at` | ISO 8601 timestamp representing when the playlist was uploaded. |

### Notes

- Target URLs must contain the /sets/ path to guarantee exact playlist retrieval.
- Supplying non-playlist links causes the endpoint to fall back to general search, which may not return the intended entity.
- The response returns high-level playlist metadata rather than individual track records.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/playlist.json`](../../../catalog/models/soundcloud/playlist.json) · Store page: https://www.sandbase.ai/model/soundcloud/playlist
