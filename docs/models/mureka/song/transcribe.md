# Mureka Music Transcription API: pricing, parameters and code examples

`mureka/song/transcribe` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Ftranscribe#inspect)

**Price:** $0.2 per run · **Modes:** async

Mureka Music Transcription converts a Mureka song or uploaded music into a ZIP archive that can include MusicXML, PDF sheet music and timestamped lyrics.

## Pricing

- **$0.2 per run** (USD)
- Formula: `0.2`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Ftranscribe#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Ftranscribe#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<audio>` with a URL for an MP3, WAV or M4A recording you own or have permission to transcribe (10 seconds to 10 minutes, up to 100 MB). To use `song_id` or `upload_audio_id` instead, remove `audio`. Supply exactly one source.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/transcribe", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/transcribe', {'audio': '<audio>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/song/transcribe", {
  "audio": "<audio>"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "mureka/song/transcribe", sandbase.Params{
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
| `audio` | string |  | MP3, WAV or M4A file or URL, 10 seconds to 10 minutes and up to 100 MB. Provide exactly one of `song_id`, `upload_audio_id` or `audio`.  |
| `title` | string |  | Optional title used for the generated transcription files, up to 50 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id`, `upload_audio_id` or `audio`.  |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id`, `upload_audio_id` or `audio`.  |

## Details

Mureka Music Transcription turns a song into sheet music: a ZIP with MusicXML, PDF score and timed lyrics when available.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One source only. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One source only. |
| `audio` | audio file or URL | — | MP3/WAV/M4A, 10 s–10 min, ≤ 100 MB. One source only. |
| `title` | string, up to 50 chars | — | Title for the output files. |

### Output

- `url`: ZIP archive with MusicXML, PDF sheet music and timestamped lyrics when available.

### Billing

$0.20 per transcribed song.

| Request | Price |
|---|---|
| One song | $0.20 |
| 5 songs | $1.00 |

Failed runs are not charged.

### Also on SandBase

Related: [`mureka/song/describe`](describe.md), [`mureka/song/recognize`](recognize.md).

---
Machine-readable: [`catalog/models/mureka/song/transcribe.json`](../../../../catalog/models/mureka/song/transcribe.json) · Store page: https://www.sandbase.ai/model/mureka/song/transcribe
