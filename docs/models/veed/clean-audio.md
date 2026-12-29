# VEED Clean Audio API: pricing, parameters and code examples

`veed/clean-audio` · audio model · VEED · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/veed.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=veed%2Fclean-audio#inspect)

**Price:** variable (reference: $0.0125) · **Modes:** async

VEED Clean Audio turns noisy speech recordings of up to 30 minutes into studio-quality 48 kHz voice with loudness normalization. It accepts audio or video files and returns the cleaned audio track.

## Pricing

- Depends on parameters (`params.audio`).

Formula: `Math.max(1.0, Math.ceil((media_duration(params.audio) ?? 1800.0) / 60.0)) * 0.0125`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=veed%2Fclean-audio#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=veed%2Fclean-audio#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "veed/clean-audio", "audio": "https://static.sandbase.ai/examples/da4e8ed5-e2e4-4fd7-974a-6a9f7a4b77ba/input/ddc7ed57-efbf-4f93-8da9-2a51e2973294.m4a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('veed/clean-audio', {'audio': 'https://static.sandbase.ai/examples/da4e8ed5-e2e4-4fd7-974a-6a9f7a4b77ba/input/ddc7ed57-efbf-4f93-8da9-2a51e2973294.m4a'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("veed/clean-audio", {
  "audio": "https://static.sandbase.ai/examples/da4e8ed5-e2e4-4fd7-974a-6a9f7a4b77ba/input/ddc7ed57-efbf-4f93-8da9-2a51e2973294.m4a"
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
	result, err := c.Run(ctx, "veed/clean-audio", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/da4e8ed5-e2e4-4fd7-974a-6a9f7a4b77ba/input/ddc7ed57-efbf-4f93-8da9-2a51e2973294.m4a",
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
| `audio` | string | yes | Audio or video file or URL to clean (wav, mp3, m4a, aac, ogg, mp4, mov, webm, ...). A video's audio track is used; multi-channel input is mixed to mono. Up to 30 minutes and 512 MB.  |
| `strength` | number |  | How much background is removed under speech: the suppression floor is 1 - strength (0.874 is about -18 dB). Lower keeps more room tone; silence between words is always cleaned. default `0.874`; range 0–1 |
| `target_lufs` | number |  | Integrated loudness of the output (ITU-R BS.1770), from -40 to -8. True peak is capped at -1.1 dBTP. default `-19`; range -40–-8 |
| `output_format` | string |  | Container for the 48 kHz mono 16-bit output. FLAC is lossless at about half the size of WAV. one of: `flac`, `wav`; default `"flac"` |

## Details

VEED Clean Audio turns noisy speech (up to 30 minutes) into studio-quality, loudness-normalized 48 kHz mono voice.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Noisy recording (audio or video), up to 30 minutes and 512 MB. |
| `strength` | number 0–1 | 0.874 | Noise suppression under speech; lower keeps more room tone. |
| `target_lufs` | number -40–-8 | -19 | Output loudness in LUFS. |
| `output_format` | `flac` / `wav` | `flac` | Output file format. |

### Output

| Field | Notes |
|---|---|
| `url` | Cleaned audio (48 kHz mono 16-bit, same length as the input). |
| `content_type` | MIME type of the file. |
| `audio_duration` | Input length in seconds. |

### Billing

$0.0125 per started minute of input audio, with a 1-minute minimum, using the measured length. If the length cannot be read, the quote assumes the 30-minute maximum.

| Audio | Price |
|---|---|
| 1 min | $0.0125 |
| 10 min | $0.125 |
| 30 min | $0.375 |

Failed runs are not charged.

### Also on SandBase

Related: [`sandbase-ai/deepfilternet-3`](../sandbase-ai/deepfilternet-3.md).

---
Machine-readable: [`catalog/models/veed/clean-audio.json`](../../../catalog/models/veed/clean-audio.json) · Store page: https://www.sandbase.ai/model/veed/clean-audio
