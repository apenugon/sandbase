# Kling Create Voice API: pricing, parameters and code examples

`kwaivgi/kling-video/create-voice` · audio model · KwaiVGI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/kwaivgi.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kwaivgi%2Fkling-video%2Fcreate-voice#inspect)

**Price:** $0.007 per call · **Modes:** async

Kling Create Voice turns a 5-30 second voice sample into a reusable custom voice ID. Pass the returned voice_id in voice_ids of kwaivgi/kling-video/v2.6/pro/image-to-video to make generated characters speak in that voice.

## Pricing

- **$0.007 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fcreate-voice#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kwaivgi%2Fkling-video%2Fcreate-voice#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kwaivgi/kling-video/create-voice", "voice_url": "https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kwaivgi/kling-video/create-voice', {'voice_url': 'https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kwaivgi/kling-video/create-voice", {
  "voice_url": "https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav"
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
	result, err := c.Run(ctx, "kwaivgi/kling-video/create-voice", sandbase.Params{
		"voice_url": "https://static.sandbase.ai/examples/efae8096-8b2c-4f1f-863a-34d32f07b751/input/7fec8eae-2ef6-40b7-a89c-797d101802c0.wav",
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
| `voice_url` | string | yes | Voice sample file or URL: .mp3/.wav audio or .mp4/.mov video, 5-30 seconds of clean speech from a single speaker.  |

## Details

Kling Create Voice registers a custom voice from a 5–30 second sample of one clean speaker and returns a `voice_id`. Use it in `voice_ids` of `kwaivgi/kling-video/v2.6/pro/image-to-video` and reference it in the prompt as `<<<voice_1>>>`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `voice_url` | audio file or URL, required | — | .mp3/.wav audio or .mp4/.mov video, 5–30 seconds, one speaker, no background noise. |

### Output

| Field | Notes |
|---|---|
| `voice_id` | Custom voice ID for Kling video generation. |
| `url` | Preview clip of the voice, when the route returns one. |

### Billing

$0.007 per voice created.

| Request | Price |
|---|---|
| One voice | $0.007 |
| 10 voices | $0.07 |

Failed runs are not charged.

### Also on SandBase

Related: [`kwaivgi/kling-video/v2.6/pro/image-to-video`](v2.6/pro/image-to-video.md), [`kwaivgi/kling-tts`](../kling-tts.md).

---
Machine-readable: [`catalog/models/kwaivgi/kling-video/create-voice.json`](../../../../catalog/models/kwaivgi/kling-video/create-voice.json) · Store page: https://www.sandbase.ai/model/kwaivgi/kling-video/create-voice
