# PixVerse Music Video API: pricing, parameters and code examples

`pixverse/music-video` · video generation model · PixVerse · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pixverse.md) · [Browse by type](../../../docs/INDEX.md#video) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pixverse%2Fmusic-video#inspect)

**Price:** variable (reference: $21.6) · **Modes:** async

PixVerse Music Video (VibeMV) turns a 10 second to 6 minute song into a music video in one of 16 visual styles, with optional character and style reference images, lyric subtitles and lip sync.

## Pricing

- Depends on parameters (`params.audio`, `params.resolution`, `usage.duration`).

Formula: `Math.min(360.0, Math.max(10.0, Math.ceil(usage.duration ?? media_duration(params.audio) ?? 360.0))) * ((params.resolution ?? "720p") == "1080p" ? 0.09 : 0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fmusic-video#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pixverse%2Fmusic-video#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<audio>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pixverse/music-video", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pixverse/music-video', {'audio': '<audio>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pixverse/music-video", {
  "audio": "<audio>"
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
	result, err := c.Run(ctx, "pixverse/music-video", sandbase.Params{
		"audio": "<audio>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

## Parameters

| name | type | required | description |
|---|---|---|---|
| `audio` | string | yes | MP3 or WAV song, 10 seconds to 6 minutes. The video matches its length.  |
| `image` | string |  | Optional character reference image.  |
| `style` | string |  | Visual style. `Custom` uses `style_image`. one of: `Custom`, `Cinematic`, `Lo-fi`, `Dreamscape`, `Woolen Felt`, `Candy`, `Golden Age`, `Voxel`, `Retro Game`, `Claymation`, `Woodland Tale`, `Impressionism` …; default `"Cinematic"` |
| `lyrics` | string |  | Optional lyrics shown as subtitles.  |
| `lip_sync` | boolean |  | Make characters mouth the vocals. Works best with a character image. default `false` |
| `resolution` | string |  | Output resolution. one of: `720p`, `1080p`; default `"720p"` |
| `music_style` | string |  | Optional musical genre to guide the visuals, for example `synthwave`.  |
| `style_image` | string |  | Optional style reference image, used only with the `Custom` style.  |
| `aspect_ratio` | string |  | Output aspect ratio. one of: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`; default `"16:9"` |

## Details

PixVerse Music Video (VibeMV) turns a song of 10 seconds to 6 minutes into a music video of the same length, in one of 16 visual styles, with optional character and style references, lyric subtitles and lip sync.
### Fields
| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio URL, required | — | MP3 or WAV, 10 seconds to 6 minutes. |
| `style` | 16 styles, e.g. `Cinematic` / `Lo-fi` / `Claymation` / `Custom` | `Cinematic` | `Custom` uses `style_image`. |
| `resolution` | `720p` / `1080p` | `720p` | Affects price. |
| `aspect_ratio` | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` | `16:9` | |
| `image` | image URL | — | Character reference. |
| `style_image` | image URL | — | Style reference for `Custom`. |
| `lyrics` | string | — | Shown as subtitles. |
| `music_style` | string | — | Genre hint for the visuals. |
| `lip_sync` | boolean | `false` | Characters mouth the vocals; best with `image`. |
### Billing
Per second of audio, rounded up, with a 10-second minimum: $0.06/s at 720p, $0.09/s at 1080p.
| Audio | 720p | 1080p |
|---|---|---|
| 10 s | $0.60 | $0.90 |
| 1 min | $3.60 | $5.40 |
| 3 min | $10.80 | $16.20 |
Failed runs are not charged.
### Prompting
- Add `lyrics` and `music_style` to steer scenes toward the song.
- Turn on `lip_sync` with a character `image` for performance-style videos.
### Also on SandBase
Related: [`pixverse/lipsync`](lipsync.md), `pixverse/v6`.

---
Machine-readable: [`catalog/models/pixverse/music-video.json`](../../../catalog/models/pixverse/music-video.json) · Store page: https://www.sandbase.ai/model/pixverse/music-video
