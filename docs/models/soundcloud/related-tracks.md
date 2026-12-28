# SoundCloud Related Tracks API: pricing, parameters and code examples

`soundcloud/related-tracks` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Frelated-tracks#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List recommended and related tracks for a given SoundCloud track ID. Returns track metadata, artist details, and engagement statistics for up to 20 tracks.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Frelated-tracks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Frelated-tracks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/related-tracks", "track_id": "1785749355"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/related-tracks', {'track_id': '1785749355'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/related-tracks", {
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
	result, err := c.Run(ctx, "soundcloud/related-tracks", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/related-tracks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `track_id` | string | yes | The track's numeric ID, the id on search, artist_tracks or tag rows.  |

## Details

This endpoint returns up to 20 tracks recommended by SoundCloud based on a source track. It requires a numeric track ID and accepts an optional limit parameter to restrict the result count. Each result includes track metadata, playback stats, tags, and artist profile details.

### Use cases

- Build automated music recommendation playlists based on a currently playing track.
- Discover similar artists and remixes within specific music genres.
- Analyze engagement metrics across related songs to benchmark track performance.
- Generate dynamic 'up next' audio queues in custom media player applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/related-tracks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"track_id": "1785749355"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `track_id` | string | Yes | The track's numeric ID, the id on search, artist_tracks or tag rows. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_tracks",
  "count": 20,
  "platform": "soundcloud",
  "results": [
    {
      "artist_avatar_url": "https://i1.sndcdn.com/avatars-WcwubmVksOt3wMj8-s1Cyfw-large.jpg",
      "artist_follower_count": 139244,
      "artist_id": "9591914",
      "artist_name": "BEAUZ",
      "artist_url": "https://soundcloud.com/beauzworld",
      "artist_verified": true,
      "artwork_url": "https://i1.sndcdn.com/artworks-yRbZBdXjxsElwHqz-JTQNrQ-large.jpg",
      "comment_count": 418,
      "download_count": 0,
      "duration_sec": 160,
      "duration_seconds": 160,
      "genre": "Hard Techno",
      "id": "1675325427",
      "license": "all-rights-reserved",
      "like_count": 113084,
      "platform": "soundcloud",
      "play_count": 3959578,
      "posted_at": "2023-11-27T04:27:57+00:00",
      "repost_count": 13267,
      "tags": [
        "hard techno"
      ],
      "text": "Download extended mix:\nhttps://hypeddit.com/beauz/myhumps\n\nListen on YouTube:\nhttps://www.youtube.com/watch?v=d-z-0Z9zeeY",
      "title": "My Humps (BEAUZ Hard Techno Remix)",
      "url": "https://soundcloud.com/beauzworld/my-humps-beauz-hard-techno-remix-1",
      "waveform_url": "https://wave.sndcdn.com/3NEsaDd3gZLX_m.json"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of related tracks returned in the response. |
| `results[].id` | Numeric identifier of the related track. |
| `results[].title` | Title of the recommended track. |
| `results[].artist_name` | Display name of the artist who posted the track. |
| `results[].genre` | Primary music genre tag assigned to the track. |
| `results[].play_count` | Total number of plays recorded for the track. |
| `results[].like_count` | Total number of user likes received by the track. |
| `results[].duration_seconds` | Track length measured in seconds. |

### Notes

- Pass track_id as a string containing the numeric track identifier.
- The endpoint returns at most 20 related tracks in a single response.
- The optional limit parameter restricts the count of returned results without fetching additional items.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/related-tracks.json`](../../../catalog/models/soundcloud/related-tracks.json) · Store page: https://www.sandbase.ai/model/soundcloud/related-tracks
