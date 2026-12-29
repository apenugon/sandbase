# Mureka File Upload API: pricing, parameters and code examples

`mureka/files/upload` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Ffiles%2Fupload#inspect)

**Price:** $0.01 per run · **Modes:** async

Mureka File Upload stores an audio, image or video file with Mureka and returns a reusable ID for other Mureka models, such as reference, melody, remix, voice or soundtrack inputs.

## Pricing

- **$0.01 per run** (USD)
- Formula: `0.01`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Ffiles%2Fupload#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Ffiles%2Fupload#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/files/upload", "file": "https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3", "purpose": "audio"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/files/upload', {'file': 'https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3', 'purpose': 'audio'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/files/upload", {
  "file": "https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3",
  "purpose": "audio"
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
	result, err := c.Run(ctx, "mureka/files/upload", sandbase.Params{
		"file": "https://static.sandbase.ai/examples/94a01361-5278-464b-8360-b337262f05e7/input/39944de1-1946-4001-8cd4-3a39b3316f1f.mp3",
		"purpose": "audio",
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
| `file` | string | yes | MP3 or M4A audio file or URL to upload (WAV is not accepted; also accepts video and image files or URLs for purpose `soundtrack`, and images for `lyrics-video`). Up to 10 MB; for purpose `soundtrack`, videos up to 100…  |
| `purpose` | string | yes | Where the returned ID will be used: `reference` → `reference_id` and `melody` → `melody_id` in `mureka/9.5/song`, `mureka/9/song`, `mureka/8/song`; `instrumental` → `instrumental_id` in the Mureka instrumental models;… one of: `reference`, `melody`, `instrumental`, `voice`, `audio`, `remix`, `soundtrack`, `lyrics-video` |

## Details

Mureka File Upload uploads a file to Mureka and returns an `id` that other Mureka models accept as `reference_id`, `melody_id`, `instrumental_id`, `upload_audio_id`, `voice_id`, `image_id`, `video_id` or `background_id`, depending on `purpose`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `file` | audio, video or image file or URL, required | — | Audio must be MP3 or M4A (WAV is rejected). Max 10 MB (soundtrack: video 100 MB, image 50 MB). |
| `purpose` | `reference` / `melody` / `instrumental` / `voice` / `audio` / `remix` / `soundtrack` / `lyrics-video`, required | — | Decides which Mureka field accepts the returned ID. |

### Output

- `id`: uploaded-file ID for the field matching `purpose`.
- `purpose`, `filename`, `bytes`, `created_at`: upload details.

### Billing

$0.01 per uploaded file.

| Request | Price |
|---|---|
| One upload | $0.01 |
| 100 uploads | $1.00 |

Failed runs are not charged.

### Also on SandBase

Related: [`mureka/9.5/song`](../9.5/song.md), [`mureka/song/edit`](../song/edit.md), [`mureka/9.5/song/remix`](../9.5/song/remix.md).

---
Machine-readable: [`catalog/models/mureka/files/upload.json`](../../../../catalog/models/mureka/files/upload.json) · Store page: https://www.sandbase.ai/model/mureka/files/upload
