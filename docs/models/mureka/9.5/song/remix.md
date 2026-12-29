# Mureka 9.5 Song Remix API: pricing, parameters and code examples

`mureka/9.5/song/remix` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/mureka.md) · [Browse by type](../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2F9.5%2Fsong%2Fremix#inspect)

**Price:** $0.5 per run · **Modes:** async

Mureka 9.5 Song Remix re-arranges a Mureka song or uploaded audio into a new style using complete lyrics and a prompt for genre, mood, instrumentation and vocal gender.

## Pricing

- **$0.5 per run** (USD)
- Formula: `0.5`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2F9.5%2Fsong%2Fremix#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2F9.5%2Fsong%2Fremix#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/9.5/song/remix", "lyrics": "[Verse]\nSunlight on the river, morning in my eyes\n[Chorus]\nSing along with me, under open skies\nSing along with me, we will learn to fly", "prompt": "Turn it into an upbeat funk track with slap bass and brass", "song_id": "174557994680323"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/9.5/song/remix', {'lyrics': '[Verse]\nSunlight on the river, morning in my eyes\n[Chorus]\nSing along with me, under open skies\nSing along with me, we will learn to fly', 'prompt': 'Turn it into an upbeat funk track with slap bass and brass', 'song_id': '174557994680323'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/9.5/song/remix", {
  "lyrics": "[Verse]\nSunlight on the river, morning in my eyes\n[Chorus]\nSing along with me, under open skies\nSing along with me, we will learn to fly",
  "prompt": "Turn it into an upbeat funk track with slap bass and brass",
  "song_id": "174557994680323"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "mureka/9.5/song/remix", sandbase.Params{
		"lyrics": "[Verse]\nSunlight on the river, morning in my eyes\n[Chorus]\nSing along with me, under open skies\nSing along with me, we will learn to fly",
		"prompt": "Turn it into an upbeat funk track with slap bass and brass",
		"song_id": "174557994680323",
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
| `lyrics` | string | yes | Complete lyrics for the remixed song, up to 5,000 characters.  |
| `prompt` | string | yes | Genre, mood, instrumentation, arrangement and vocal gender of the remix, up to 1,024 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id` or `upload_audio_id`.  |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `remix`. Provide exactly one of `song_id` or `upload_audio_id`. Source audio must be 10–480 seconds. Vocal-only, accompaniment-only and instrumental tracks are supported.  |

## Details

Mureka 9.5 Song Remix re-arranges a song (10–480 seconds, including vocal-only, accompaniment-only and instrumental tracks) into the style described in `prompt`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One of `song_id` / `upload_audio_id`. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `remix`). One of `song_id` / `upload_audio_id`. |
| `lyrics` | string, required, up to 5,000 chars | — | Complete lyrics for the remix. |
| `prompt` | string, required, up to 1,024 chars | — | Target genre, mood and arrangement. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.5 per song. Each request returns one result.

| Request | Price |
|---|---|
| One song | $0.50 |
| 10 songs | $5.00 |

Failed runs are not charged.

### Prompting

- Supply the full lyrics of the song, not only the changed part.

### Also on SandBase

Related: [`mureka/8/song/remix`](../../8/song/remix.md).

---
Machine-readable: [`catalog/models/mureka/9.5/song/remix.json`](../../../../../catalog/models/mureka/9.5/song/remix.json) · Store page: https://www.sandbase.ai/model/mureka/9.5/song/remix
