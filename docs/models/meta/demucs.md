# Demucs API: pricing, parameters and code examples

`meta/demucs` · audio model · Meta · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meta.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meta%2Fdemucs#inspect)

**Price:** variable (reference: $0.042) · **Modes:** async

Demucs by Meta separates a song into vocals, drums, bass, and other stems, plus guitar and piano with the 6-stem htdemucs_6s model, and returns each stem as its own audio file.

## Pricing

- Depends on parameters (`params.audio`, `usage.duration`).

Formula: `Math.ceil(usage.duration ?? media_duration(params.audio) ?? 600.0) * 0.0007`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fdemucs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=meta%2Fdemucs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "meta/demucs", "audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meta/demucs', {'audio': 'https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("meta/demucs", {
  "audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3"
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
	result, err := c.Run(ctx, "meta/demucs", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/0a0d0297-def8-4c83-b0ea-7c85683384e5/input/495c75cc-ee64-4e72-920b-adf2cee5a542.mp3",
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
| `audio` | string | yes | Song file or URL to separate into stems.  |
| `output_format` | string |  | Audio format of the separated stems. one of: `wav`, `mp3`; default `"mp3"` |
| `separation_model` | string |  | Demucs model used for separation. Only htdemucs_6s returns guitar and piano stems. one of: `htdemucs`, `htdemucs_ft`, `htdemucs_6s`, `hdemucs_mmi`, `mdx`, `mdx_extra`, `mdx_q`, `mdx_extra_q`; default `"htdemucs_6s"` |

## Details

Demucs by Meta splits a song into separate stems: vocals, drums, bass, and other, plus guitar and piano with `htdemucs_6s`.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | Song to separate. |
| `separation_model` | `htdemucs` / `htdemucs_ft` / `htdemucs_6s` / `hdemucs_mmi` / `mdx` / `mdx_extra` / `mdx_q` / `mdx_extra_q` | `htdemucs_6s` | Demucs variant; `htdemucs_6s` adds guitar and piano. |
| `output_format` | `wav` / `mp3` | `mp3` | Format of each stem. |

### Output

| Field | Notes |
|---|---|
| `url` | Vocals stem. |
| `drums_url` | Drums stem. |
| `bass_url` | Bass stem. |
| `other_url` | Everything else. |
| `guitar_url` | Guitar stem (`htdemucs_6s` only). |
| `piano_url` | Piano stem (`htdemucs_6s` only). |

### Billing

$0.0007 per started second of input audio. The quote uses the measured audio length.

| Audio | Price |
|---|---|
| 1 min | $0.042 |
| 3 min | $0.126 |
| 10 min | $0.42 |

Failed runs are not charged.

### Also on SandBase

Related: [`meta/sam-audio/separate`](sam-audio/separate.md).

---
Machine-readable: [`catalog/models/meta/demucs.json`](../../../catalog/models/meta/demucs.json) · Store page: https://www.sandbase.ai/model/meta/demucs
