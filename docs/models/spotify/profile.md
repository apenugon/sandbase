# Spotify Entity Details API: pricing, parameters and code examples

`spotify/profile` · data API · Spotify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/spotify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=spotify%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up metadata and track listings for Spotify entities using an open.spotify.com URL, Spotify URI, or raw entity ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/profile", "url": "https://open.spotify.com/album/4aawyAB9vmqN3uQ7FjRGTy"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('spotify/profile', {'url': 'https://open.spotify.com/album/4aawyAB9vmqN3uQ7FjRGTy'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("spotify/profile", {
  "url": "https://open.spotify.com/album/4aawyAB9vmqN3uQ7FjRGTy"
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
	result, err := c.Run(ctx, "spotify/profile", sandbase.Params{
		"url": "https://open.spotify.com/album/4aawyAB9vmqN3uQ7FjRGTy",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/spotify/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target open.spotify.com link, spotify:type:ID URI, or raw entity ID corresponding to the chosen action (artist, track, album, or playlist). Input types must match the endpoint action and cannot be…  |

## Details

This endpoint returns detailed metadata for Spotify media entities, including titles, artists, release dates, track counts, and nested track items. It accepts an open.spotify.com URL, a Spotify URI, or a raw entity ID as the target input. Results include direct media links, cover image URLs, and duration information.

### Use cases

- Extract tracklists and track durations from an album link for a music database.
- Retrieve record label and release date metadata to catalog audio releases.
- Fetch cover artwork and album titles to display in a media player interface.
- Verify Spotify entity IDs and URLs across internal music catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/spotify/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://open.spotify.com/album/4aawyAB9vmqN3uQ7FjRGTy"}'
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
  "action": "profile",
  "platform": "spotify",
  "results": {
    "artists": [
      "Pitbull"
    ],
    "id": "4aawyAB9vmqN3uQ7FjRGTy",
    "image_url": "https://i.scdn.co/image/ab67616d00001e022c5b24ecfa39523a75c993c4",
    "label": "Mr.305/Polo Grounds Music/RCA Records",
    "name": "Global Warming",
    "platform": "spotify",
    "release_date": "2012-11-16",
    "track_count": 18,
    "tracks": [
      {
        "duration_ms": 85400,
        "id": "6OmhkSOpvYBokMKQxpIGx2",
        "name": "Global Warming (feat. Sensato)"
      }
    ],
    "type": "album",
    "url": "https://open.spotify.com/album/4aawyAB9vmqN3uQ7FjRGTy"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The endpoint action executed for the request. |
| `platform` | The streaming service name. |
| `results.id` | The unique Spotify identifier for the entity. |
| `results.name` | The title or name of the album or media entity. |
| `results.artists[]` | The name of an artist associated with the entity. |
| `results.release_date` | The release date of the album. |
| `results.track_count` | The total number of tracks included in the entity. |
| `results.tracks[].id` | The unique Spotify identifier for an individual track. |
| `results.tracks[].name` | The title of the individual track. |
| `results.tracks[].duration_ms` | The duration of the individual track in milliseconds. |

### Notes

- Accepts open.spotify.com links, spotify:type:ID URIs, or raw entity IDs.
- Input format must correspond to the target entity type (such as album, track, artist, or playlist).
- Nested track items contain track names, identifiers, and durations in milliseconds.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/spotify/profile.json`](../../../catalog/models/spotify/profile.json) · Store page: https://www.sandbase.ai/model/spotify/profile
