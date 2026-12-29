# Mureka Stem Separation API: pricing, parameters and code examples

`mureka/song/stem` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Fstem#inspect)

**Price:** $0.06–$0.7 per run in these examples (actual price may fall outside this range) · **Modes:** async

Mureka Stem Separation splits a song into separate vocal and instrument stems and returns them as a ZIP archive, with MIDI stems on supported separation models.

## Pricing

- Depends on parameters (`params.stem_model`).

| parameters | USD |
|---|---|
| stem_model="audio-separation-1" | 0.06 |
| stem_model="audio-separation-2" | 0.7 |
| stem_model="audio-separation-3" | 0.2 |

Formula: `((params.stem_model ?? "audio-separation-3") == "audio-separation-1" ? 0.06 : ((params.stem_model ?? "audio-separation-3") == "audio-separation-2" ? 0.7 : 0.2))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Fstem#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Fstem#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<audio>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/stem", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/stem', {'audio': '<audio>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/song/stem", {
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
	result, err := c.Run(ctx, "mureka/song/stem", sandbase.Params{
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
| `audio` | string | yes | MP3 or M4A song file or URL to separate, up to 10 MB.  |
| `stem_model` | string |  | Separation model. It decides the available stems, MIDI output and price. one of: `audio-separation-1`, `audio-separation-2`, `audio-separation-3`; default `"audio-separation-3"` |

## Details

Mureka Stem Separation splits an MP3 or M4A song (up to 10 MB) into stems; the available stems and MIDI output depend on `stem_model`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | MP3 or M4A, up to 10 MB. |
| `stem_model` | `audio-separation-1` / `audio-separation-2` / `audio-separation-3` | `audio-separation-3` | Decides stems, MIDI output and price. |

### Output

- `url`: ZIP archive of the separated audio stems.
- `midi_url`: ZIP archive of MIDI stems, when available.

### Billing

Charged per separated song; the price depends on `stem_model`.

| Stem model | Price |
|---|---|
| `audio-separation-1` | $0.06 |
| `audio-separation-3` (default) | $0.20 |
| `audio-separation-2` | $0.70 |

Failed runs are not charged.

### Also on SandBase

Related: [`mureka/8/track`](../8/track.md).

---
Machine-readable: [`catalog/models/mureka/song/stem.json`](../../../../catalog/models/mureka/song/stem.json) · Store page: https://www.sandbase.ai/model/mureka/song/stem
