# ACE-Step Audio to Audio API: pricing, parameters and code examples

`ace/ace-step/audio-to-audio` · audio model · ACE Studio · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/ace-studio.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ace%2Face-step%2Faudio-to-audio#inspect)

**Price:** variable (reference: $0.012) · **Modes:** async

ACE-Step Audio to Audio remixes an existing song with new genre tags, or rewrites only its lyrics while keeping the music, guided by the original tags and lyrics.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `(usage.duration ?? media_duration(params.audio) ?? 240.0) * 0.0002`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ace%2Face-step%2Faudio-to-audio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ace%2Face-step%2Faudio-to-audio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ace/ace-step/audio-to-audio", "audio": "https://static.sandbase.ai/examples/449888af-02bf-4de5-95e1-e761c760c295/input/7eff7862-3c66-44cc-9c78-9db14e0664f0.wav", "edit_mode": "remix", "original_tags": "lofi, hiphop, drum and bass, trap, chill", "tags": "jazz, smooth saxophone, upright bass, brushed drums, chill"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ace/ace-step/audio-to-audio', {'audio': 'https://static.sandbase.ai/examples/449888af-02bf-4de5-95e1-e761c760c295/input/7eff7862-3c66-44cc-9c78-9db14e0664f0.wav', 'edit_mode': 'remix', 'original_tags': 'lofi, hiphop, drum and bass, trap, chill', 'tags': 'jazz, smooth saxophone, upright bass, brushed drums, chill'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ace/ace-step/audio-to-audio", {
  "audio": "https://static.sandbase.ai/examples/449888af-02bf-4de5-95e1-e761c760c295/input/7eff7862-3c66-44cc-9c78-9db14e0664f0.wav",
  "edit_mode": "remix",
  "original_tags": "lofi, hiphop, drum and bass, trap, chill",
  "tags": "jazz, smooth saxophone, upright bass, brushed drums, chill"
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
	result, err := c.Run(ctx, "ace/ace-step/audio-to-audio", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/449888af-02bf-4de5-95e1-e761c760c295/input/7eff7862-3c66-44cc-9c78-9db14e0664f0.wav",
		"edit_mode": "remix",
		"original_tags": "lofi, hiphop, drum and bass, trap, chill",
		"tags": "jazz, smooth saxophone, upright bass, brushed drums, chill",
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
| `seed` | integer |  | Random seed for reproducible results. Leave empty for a random seed.  |
| `tags` | string | yes | Comma-separated genre and style tags for the new version.  |
| `audio` | string | yes | Source song file or URL to edit.  |
| `lyrics` | string |  | Lyrics to sing. Leave empty or use [inst] / [instrumental] for no vocals. Use structure tags such as [verse], [chorus], and [bridge]. default `""` |
| `edit_mode` | string |  | remix changes the style; lyrics rewrites only the lyrics. one of: `lyrics`, `remix`; default `"remix"` |
| `original_seed` | integer |  | Seed used to generate the source audio, if known.  |
| `original_tags` | string | yes | Comma-separated tags that describe the source audio.  |
| `original_lyrics` | string |  | Lyrics of the source audio. default `""` |

## Details

ACE-Step Audio to Audio remixes a song with new tags, or swaps its lyrics while keeping the music.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Source song. |
| `tags` | string, required | — | Tags for the new version. |
| `original_tags` | string, required | — | Tags that describe the source. |
| `edit_mode` | `lyrics` / `remix` | `remix` | `remix` changes style; `lyrics` changes only the words. |
| `lyrics` | string | `""` | New lyrics. |
| `original_lyrics` | string | `""` | Lyrics of the source. |
| `seed` | integer | random | Fix it to compare changes. |
| `original_seed` | integer | — | Seed of the source, if it came from ACE-Step. |

### Output

| Field | Notes |
|---|---|
| `url` | WAV file. |
| `tags` | Genre tags used. |
| `lyrics` | Lyrics used. |
| `seed` | Seed used; pass it back to reproduce. |

### Billing

$0.0002 per second of generated audio. The quote uses the source audio length; the final charge uses the output length.

| Length | Price |
|---|---|
| 30 s | $0.006 |
| 60 s | $0.012 |
| 240 s | $0.048 |

Failed runs are not charged.

### Prompting

- For `lyrics` mode, keep `tags` equal to `original_tags` and change only `lyrics`.

### Also on SandBase

Related: [`ace/ace-step`](../ace-step.md), [`ace/ace-step/prompt-to-audio`](prompt-to-audio.md), [`ace/ace-step/audio-inpaint`](audio-inpaint.md), [`ace/ace-step/audio-outpaint`](audio-outpaint.md).

---
Machine-readable: [`catalog/models/ace/ace-step/audio-to-audio.json`](../../../../catalog/models/ace/ace-step/audio-to-audio.json) · Store page: https://www.sandbase.ai/model/ace/ace-step/audio-to-audio
