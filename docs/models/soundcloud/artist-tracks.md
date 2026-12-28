# SoundCloud Artist Latest Tracks API: pricing, parameters and code examples

`soundcloud/artist-tracks` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-tracks#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List the most recent public tracks uploaded by a SoundCloud artist using their profile URL or artist ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-tracks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-tracks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-tracks", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-tracks', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-tracks", {
  "url": "https://soundcloud.com/flume"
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
	result, err := c.Run(ctx, "soundcloud/artist-tracks", sandbase.Params{
		"url": "https://soundcloud.com/flume",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/artist-tracks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns up to 20 of the newest public tracks from a specified SoundCloud artist. It requires an artist profile URL, track URL, or numeric artist ID as input. Each item includes track metadata, playback counts, and engagement metrics.

### Use cases

- Monitor newly released music from target artists for playlist curation.
- Track early engagement metrics such as plays and likes on recent uploads.
- Display recent uploads on artist fan pages and discography dashboards.
- Collect track identifiers, duration, and artwork URLs for catalog indexing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-tracks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/flume"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_tracks",
  "count": 17,
  "platform": "soundcloud",
  "results": [
    {
      "artist_avatar_url": "https://i1.sndcdn.com/avatars-sAZPcKyZpXJ0J0u5-JHfNSg-large.jpg",
      "artist_follower_count": 2229597,
      "artist_id": "2976616",
      "artist_name": "Flume",
      "artist_url": "https://soundcloud.com/flume",
      "artist_verified": true,
      "artwork_url": "https://i1.sndcdn.com/artworks-bvBQ1BhZQSM2-0-large.jpg",
      "comment_count": 23,
      "download_count": 0,
      "duration_sec": 126,
      "duration_seconds": 126,
      "genre": "Electronic",
      "id": "2119863225",
      "license": "all-rights-reserved",
      "like_count": 1180,
      "platform": "soundcloud",
      "play_count": 39028,
      "posted_at": "2025-08-22T00:00:00+00:00",
      "repost_count": 93,
      "title": "All Of The Worlds",
      "url": "https://soundcloud.com/flume/all-of-the-worlds",
      "waveform_url": "https://wave.sndcdn.com/0AX3G8zwAkiV_m.json"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of track results returned in the response. |
| `results[].id` | Unique numeric identifier for the track. |
| `results[].title` | Title of the track. |
| `results[].url` | Direct URL to the track on SoundCloud. |
| `results[].posted_at` | Timestamp indicating when the track was uploaded. |
| `results[].duration_seconds` | Total length of the track in seconds. |
| `results[].play_count` | Total number of plays recorded for the track. |
| `results[].like_count` | Total number of likes received by the track. |
| `results[].artwork_url` | Direct link to the track's cover image. |

### Notes

- The url parameter accepts an artist profile link, a track link, or a raw numeric artist ID.
- Returns up to 20 of the newest tracks in a single request.
- The limit parameter only truncates the returned result set and does not retrieve older tracks.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-tracks.json`](../../../catalog/models/soundcloud/artist-tracks.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-tracks
