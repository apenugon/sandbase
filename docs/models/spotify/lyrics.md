# Spotify Track Lyrics API: pricing, parameters and code examples

`spotify/lyrics` · data API · Spotify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/spotify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=spotify%2Flyrics#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Get plain text lyrics and synchronized line timestamps for a track using its Spotify URL, URI, or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Flyrics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=spotify%2Flyrics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spotify/lyrics", "url": "https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('spotify/lyrics', {'url': 'https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("spotify/lyrics", {
  "url": "https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT"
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
	result, err := c.Run(ctx, "spotify/lyrics", sandbase.Params{
		"url": "https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/spotify/lyrics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The track: an open.spotify.com/track/ link, a spotify:track: URI or the 22-character track ID. An instrumental track, or one without lyrics on Spotify, returns an empty result that is not charged.  |

## Details

This endpoint retrieves lyric text and timestamped line segments for Spotify tracks. It accepts a track link, a Spotify URI, or a 22-character track identifier. Output includes full lyric text, language detection, and second-level timing marks when synchronization is available.

### Use cases

- Display synchronized scrolling lyrics alongside media playback.
- Extract song text for lyrical theme analysis and language classification.
- Verify if a song includes vocal lyrics or is an instrumental track.
- Build a searchable index of song verses mapped to Spotify track IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/spotify/lyrics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The track: an open.spotify.com/track/ link, a spotify:track: URI or the 22-character track ID. An instrumental track, or one without lyrics on Spotify, returns an empty result that is not charged. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "lyrics",
  "platform": "spotify",
  "results": {
    "collected_at": "2026-12-27T14:55:40+00:00",
    "id": "4cOdK2wGLETKBW3PvgPWqT",
    "is_synced": true,
    "language": "en",
    "lyrics_source": "Musixmatch",
    "platform": "spotify",
    "segment_count": 58,
    "segments": [
      {
        "start_sec": 18.87,
        "text": "We're no strangers to love"
      }
    ],
    "text": "We're no strangers to love\nYou know the rules and so do I\nA full commitment's what I'm thinking of\nYou wouldn't get this from any other guy\nI just wanna tell...",
    "url": "https://open.spotify.com/track/4cOdK2wGLETKBW3PvgPWqT"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The 22-character Spotify track identifier. |
| `results.is_synced` | Indicates whether timestamps are aligned to the audio. |
| `results.language` | Language code detected for the lyric text. |
| `results.lyrics_source` | The third-party provider supplying the lyric text. |
| `results.segment_count` | Total count of lyric lines returned. |
| `results.segments[].start_sec` | Timestamp in seconds marking when the lyric line begins. |
| `results.segments[].text` | The text of the specific lyric line. |
| `results.text` | Complete lyrics formatted as a single string with line breaks. |

### Notes

- The url input accepts an open.spotify.com track link, a spotify:track: URI, or a 22-character track ID.
- Instrumental tracks and songs without catalog lyrics return an empty result.
- Line timestamps (start_sec) are present when is_synced is true, while end times are typically omitted.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/spotify/lyrics.json`](../../../catalog/models/spotify/lyrics.json) · Store page: https://www.sandbase.ai/model/spotify/lyrics
