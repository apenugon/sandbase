# Zonos 2 API: pricing, parameters and code examples

`sandbase-ai/zonos-2` · audio model · SandBase AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/sandbase-ai-2.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sandbase-ai%2Fzonos-2#inspect)

**Price:** variable (reference: $0.01) · **Modes:** async

Zonos 2 by Zyphra clones a voice from a short reference clip and speaks new text in that voice across many languages, with a switch between closer voice match and more expressive delivery.

## Pricing

- Depends on parameters (`usage.duration`).

Formula: `(usage.duration ?? 60.0) / 60.0 * 0.01`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fzonos-2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sandbase-ai%2Fzonos-2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sandbase-ai/zonos-2", "accurate_mode": false, "clean_speaker_background": true, "language": "ja", "reference_audio": "https://static.sandbase.ai/examples/ddd6eb6c-e131-44ad-b3a1-60368584a151/input/99ea3b66-ab90-4a62-9611-780fbe779384.wav", "text": "祖父は六十年、竹かごを編み続けてきました。一本の竹から、細いひごを何百本も作るんです。"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sandbase-ai/zonos-2', {'accurate_mode': False, 'clean_speaker_background': True, 'language': 'ja', 'reference_audio': 'https://static.sandbase.ai/examples/ddd6eb6c-e131-44ad-b3a1-60368584a151/input/99ea3b66-ab90-4a62-9611-780fbe779384.wav', 'text': '祖父は六十年、竹かごを編み続けてきました。一本の竹から、細いひごを何百本も作るんです。'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sandbase-ai/zonos-2", {
  "accurate_mode": false,
  "clean_speaker_background": true,
  "language": "ja",
  "reference_audio": "https://static.sandbase.ai/examples/ddd6eb6c-e131-44ad-b3a1-60368584a151/input/99ea3b66-ab90-4a62-9611-780fbe779384.wav",
  "text": "祖父は六十年、竹かごを編み続けてきました。一本の竹から、細いひごを何百本も作るんです。"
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
	result, err := c.Run(ctx, "sandbase-ai/zonos-2", sandbase.Params{
		"accurate_mode": false,
		"clean_speaker_background": true,
		"language": "ja",
		"reference_audio": "https://static.sandbase.ai/examples/ddd6eb6c-e131-44ad-b3a1-60368584a151/input/99ea3b66-ab90-4a62-9611-780fbe779384.wav",
		"text": "祖父は六十年、竹かごを編み続けてきました。一本の竹から、細いひごを何百本も作るんです。",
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
| `seed` | integer |  | Random seed for reproducible results. Omit for a random seed. range 0– |
| `text` | string | yes | Text to speak in the cloned voice.  |
| `language` | string |  | Text-normalization language code: en_us, en_gb, fr_fr, de, es, it, pt_br, ja, cmn, ko. Other codes skip normalization. default `"en_us"` |
| `accurate_mode` | boolean |  | True gives a closer voice match; false is more expressive. default `true` |
| `reference_audio` | string | yes | Reference voice to clone, as an audio file or URL. A short, clean sample works best.  |
| `clean_speaker_background` | boolean |  | Mark the reference audio as having a clean background. default `false` |

## Details

Zyphra Zonos 2 clones a voice from a short reference clip and speaks your text in it, returning 44.1 kHz mono WAV.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `reference_audio` | audio file or URL, required | — | Voice to clone; a short, clean sample works best. |
| `text` | string, required | — | Text to speak. |
| `language` | string | `en_us` | Normalization code: `en_us`, `en_gb`, `fr_fr`, `de`, `es`, `it`, `pt_br`, `ja`, `cmn`, `ko`. |
| `accurate_mode` | boolean | true | true = closer voice match, false = more expressive. |
| `clean_speaker_background` | boolean | false | Set true when the reference clip has no background noise. |
| `seed` | integer ≥ 0 | — | Fix it to reproduce a result. |

### Billing

$0.01 per minute of generated audio, prorated by the second. The charge uses the measured output length; the estimate before the run assumes 1 minute.

| Output length | Price |
|---|---|
| 30 s | $0.005 |
| 1 min | $0.01 |
| 5 min | $0.05 |

Failed runs are not charged.

### Prompting

- Use 10–30 s of clean single-speaker audio as the reference.

---
Machine-readable: [`catalog/models/sandbase-ai/zonos-2.json`](../../../catalog/models/sandbase-ai/zonos-2.json) · Store page: https://www.sandbase.ai/model/sandbase-ai/zonos-2
