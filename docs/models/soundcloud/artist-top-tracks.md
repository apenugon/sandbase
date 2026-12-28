# SoundCloud Artist Top Tracks API: pricing, parameters and code examples

`soundcloud/artist-top-tracks` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-top-tracks#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

Get up to 20 of an artist's most played tracks on SoundCloud using an artist profile URL, track URL, or user ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-top-tracks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-top-tracks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-top-tracks", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-top-tracks', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-top-tracks", {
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
	result, err := c.Run(ctx, "soundcloud/artist-top-tracks", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/artist-top-tracks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Retrieve an artist's highest-performing tracks on SoundCloud along with stream metrics, engagement counts, and track metadata. Input an artist profile link, an individual track link, or a numeric artist ID. An optional limit parameter restricts the total number of tracks returned.

### Use cases

- Identify an artist's most popular songs for music research and trend analysis.
- Generate playlists featuring a musician's signature hits.
- Assess listener engagement and total play counts for talent evaluation.
- Display top track rankings on third-party music discovery profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-top-tracks" \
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
  "action": "artist_top_tracks",
  "count": 20,
  "platform": "soundcloud",
  "results": [
    {
      "artist_avatar_url": "https://i1.sndcdn.com/avatars-sAZPcKyZpXJ0J0u5-JHfNSg-large.jpg",
      "artist_follower_count": 2229597,
      "artist_id": "2976616",
      "artist_name": "Flume",
      "artist_url": "https://soundcloud.com/flume",
      "artist_verified": true,
      "artwork_url": "https://i1.sndcdn.com/artworks-000143264206-mtz96c-large.jpg",
      "comment_count": 5169,
      "download_count": 0,
      "duration_sec": 235,
      "duration_seconds": 235,
      "genre": "SKIN",
      "id": "242136202",
      "license": "all-rights-reserved",
      "like_count": 1208255,
      "platform": "soundcloud",
      "play_count": 73855576,
      "posted_at": "2016-01-15T19:58:21+00:00",
      "repost_count": 152386,
      "tags": [
        "Electronic"
      ],
      "text": "NEW MUSIC! 'Never Be Like You feat. Kai'. We were sending ideas back and forth online, then met up in NYC and this is what we did.\n\nOrder the Skin vinyl at h...",
      "title": "Never Be Like You feat. Kai",
      "url": "https://soundcloud.com/flume/never-be-like-you-feat-kai",
      "waveform_url": "https://wave.sndcdn.com/MbBdtPjFhZLX_m.json"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier of the track. |
| `results[].title` | The title of the track. |
| `results[].artist_name` | The display name of the artist who uploaded the track. |
| `results[].play_count` | The total number of times the track has been played. |
| `results[].like_count` | The total number of likes the track has accumulated. |
| `results[].repost_count` | The total number of reposts for the track. |
| `results[].duration_seconds` | The total length of the track in seconds. |
| `results[].posted_at` | The date and time when the track was uploaded in UTC. |

### Notes

- Accepts a full artist profile URL, a track URL (which resolves to the uploader), or a numeric user ID.
- Returns up to 20 top tracks per query.
- Setting the limit parameter trims the output results but does not fetch additional pages.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-top-tracks.json`](../../../catalog/models/soundcloud/artist-top-tracks.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-top-tracks
