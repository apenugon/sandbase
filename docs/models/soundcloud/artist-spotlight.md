# SoundCloud Artist Spotlight API: pricing, parameters and code examples

`soundcloud/artist-spotlight` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-spotlight#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List pinned tracks and playlists from a SoundCloud artist profile using their profile URL or artist ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-spotlight#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-spotlight#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-spotlight", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-spotlight', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-spotlight", {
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
	result, err := c.Run(ctx, "soundcloud/artist-spotlight", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/artist-spotlight` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The artist's SoundCloud profile link, such as https://soundcloud.com/flume, or the numeric artist ID.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Returns the tracks and playlists pinned to the spotlight section at the top of an artist's SoundCloud profile. It provides item details including titles, types, artwork, duration, and like counts. The endpoint requires an artist profile URL or numeric ID, with an optional limit to restrict the number of items.

### Use cases

- Track which tracks or playlists an artist currently highlights on their profile.
- Monitor engagement metrics such as like counts on an artist's featured releases.
- Determine whether an artist is actively promoting a playlist or an individual track.
- Retrieve artwork and direct links for an artist's prioritized audio content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-spotlight" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/flume"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The artist's SoundCloud profile link, such as https://soundcloud.com/flume, or the numeric artist ID. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_spotlight",
  "count": 2,
  "platform": "soundcloud",
  "results": [
    {
      "artist_id": "2976616",
      "artist_name": "Flume",
      "artwork_url": "https://i1.sndcdn.com/artworks-545908a4-40e4-4c6b-845e-7acf27ded429-0-large.jpg",
      "collected_at": "2026-12-27T18:16:52+00:00",
      "created_at": "2025-06-26T14:13:45+00:00",
      "duration_sec": "1931",
      "duration_seconds": "1931",
      "genre": "Electronic",
      "item_id": "2042574897",
      "item_type": "playlist",
      "like_count": 1030,
      "platform": "soundcloud",
      "rank": 1,
      "spotlight_id": "playlist-spotlight:2042574897",
      "title": "DUMB",
      "url": "https://soundcloud.com/flume/sets/dumb-499556491"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of spotlight items returned in the response. |
| `results[].artist_name` | Display name of the artist who pinned the item. |
| `results[].item_id` | Unique SoundCloud identifier for the pinned track or playlist. |
| `results[].item_type` | Classification of the pinned release, such as track or playlist. |
| `results[].title` | Title of the pinned track or playlist. |
| `results[].rank` | Display order position of the item within the artist spotlight. |
| `results[].like_count` | Total number of likes received by the item. |
| `results[].duration_seconds` | Total playback time of the release in seconds. |
| `results[].url` | Direct web link to the pinned release on SoundCloud. |

### Notes

- Accepts either a full SoundCloud artist URL or a numeric artist ID in the url parameter.
- Artists can feature up to 5 pinned items; profiles without a spotlight return an empty results array.
- Setting the limit parameter trims the returned results but does not fetch additional items.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-spotlight.json`](../../../catalog/models/soundcloud/artist-spotlight.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-spotlight
