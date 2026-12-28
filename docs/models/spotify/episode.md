# Spotify Podcast Episode Details API: pricing, parameters and code examples

`spotify/episode` · data API · Spotify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/spotify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=spotify%2Fepisode#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get metadata and media details for a specific Spotify podcast episode using its URL, URI, or episode ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fepisode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Fepisode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/episode", "url": "https://open.spotify.com/episode/5occfu31yAPibi0GNjQBNT"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('spotify/episode', {'url': 'https://open.spotify.com/episode/5occfu31yAPibi0GNjQBNT'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("spotify/episode", {
  "url": "https://open.spotify.com/episode/5occfu31yAPibi0GNjQBNT"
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
	result, err := c.Run(ctx, "spotify/episode", sandbase.Params{
		"url": "https://open.spotify.com/episode/5occfu31yAPibi0GNjQBNT",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/spotify/episode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The podcast episode: an open.spotify.com/episode/ link, a spotify:episode: URI or the 22-character episode ID.  |

## Details

This endpoint returns detailed information for an individual Spotify podcast episode, including the title, description, duration, parent show details, and available media links. It requires an episode web URL, a Spotify URI, or a 22-character episode ID as input. Optional fields like HTML descriptions and preview links appear only when provided by the platform.

### Use cases

- Extract episode show notes and duration to populate an external podcast directory.
- Check whether an episode contains explicit content or includes a video feed.
- Retrieve audio preview URLs and artwork links to embed in media player widgets.
- Track episode release dates and host information for podcast analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/spotify/episode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://open.spotify.com/episode/5occfu31yAPibi0GNjQBNT"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The podcast episode: an open.spotify.com/episode/ link, a spotify:episode: URI or the 22-character episode ID. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "episode",
  "platform": "spotify",
  "results": {
    "collected_at": "2026-12-27T14:55:36+00:00",
    "description": "Deric Poston and Ehsan Ahmad are stand-up comedians and hosts of \"The Solid Show with Deric and Ehsan.\"www.youtube.com/@TheSolidShow1www.patreon.com/cw/TheSo...",
    "description_html": "<p>Deric Poston and Ehsan Ahmad are stand-up comedians and hosts of &#34;The Solid Show with Deric and Ehsan.&#34;<br />www.youtube.com/&#64;TheSolidShow1<br...",
    "duration_ms": 10380000,
    "has_video": true,
    "id": "5occfu31yAPibi0GNjQBNT",
    "image_url": "https://i.scdn.co/image/ab6765630000ba8ae606616f9cbb2f67d159b93c",
    "is_explicit": true,
    "is_playable": true,
    "name": "#2588 - Deric Poston & Ehsan Ahmad",
    "platform": "spotify",
    "preview_url": "https://p.scdn.co/mp3-preview/c4da18b53733eb094c637d560ea447f7e6a328cc.mp3",
    "published_at": "2026-11-27T18:00:00+00:00",
    "publisher": "Joe Rogan",
    "show_id": "4rOoJ6Egrf8K2IrywzwOMk",
    "show_name": "The Joe Rogan Experience",
    "show_url": "https://open.spotify.com/show/4rOoJ6Egrf8K2IrywzwOMk",
    "thumbnail_url": "https://image-cdn-ak.spotifycdn.com/image/ab6772ab000030aef1901b94fd2a12dc222ad177",
    "url": "https://open.spotify.com/episode/5occfu31yAPibi0GNjQBNT"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique 22-character identifier of the episode. |
| `results.name` | The title of the podcast episode. |
| `results.description` | The plain text summary or show notes for the episode. |
| `results.duration_ms` | The runtime of the episode in milliseconds. |
| `results.published_at` | The ISO 8601 timestamp indicating when the episode became available, accurate to the minute. |
| `results.is_explicit` | A boolean indicating whether the episode contains explicit content. |
| `results.has_video` | A boolean indicating whether the episode includes a video stream. |
| `results.show_name` | The title of the podcast show associated with the episode. |
| `results.preview_url` | A direct URL to an audio sample from the episode. |

### Notes

- Accepts an open.spotify.com episode link, a spotify:episode: URI, or a 22-character ID.
- The timestamp in published_at provides time precision down to the minute.
- Fields such as description_html, language, video_preview_url, and thumbnail_url are omitted if unavailable.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/spotify/episode.json`](../../../catalog/models/spotify/episode.json) · Store page: https://www.sandbase.ai/model/spotify/episode
