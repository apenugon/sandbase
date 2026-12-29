# Chatterbox Multilingual Text to Speech API: pricing, parameters and code examples

`resemble-ai/chatterbox/text-to-speech/multilingual` · audio model · Resemble AI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/resemble-ai.md) · [Browse by type](../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=resemble-ai%2Fchatterbox%2Ftext-to-speech%2Fmultilingual#inspect)

**Price:** $0.002125 per run in this example (actual price may vary) · **Modes:** async

Chatterbox Multilingual by Resemble AI speaks short text in 23 languages with a default voice per language or a cloned voice from a reference clip, plus an expressiveness control.

## Pricing

- Depends on parameters (`params.text`).

| parameters | USD |
|---|---|
| defaults | 0.002125 |

Formula: `len(params.text ?? "") / 1000 * 0.025`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox%2Ftext-to-speech%2Fmultilingual#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=resemble-ai%2Fchatterbox%2Ftext-to-speech%2Fmultilingual#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resemble-ai/chatterbox/text-to-speech/multilingual", "language": "english", "text": "Last month, we reached a new milestone with two billion views on our YouTube channel."}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resemble-ai/chatterbox/text-to-speech/multilingual', {'language': 'english', 'text': 'Last month, we reached a new milestone with two billion views on our YouTube channel.'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("resemble-ai/chatterbox/text-to-speech/multilingual", {
  "language": "english",
  "text": "Last month, we reached a new milestone with two billion views on our YouTube channel."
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
	result, err := c.Run(ctx, "resemble-ai/chatterbox/text-to-speech/multilingual", sandbase.Params{
		"language": "english",
		"text": "Last month, we reached a new milestone with two billion views on our YouTube channel.",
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
| `seed` | integer |  | Random seed for reproducible results. Omit for a random seed.  |
| `text` | string | yes | The text to convert to speech (up to 300 characters).  |
| `language` | string |  | Language of the text; selects the default voice for that language. Ignored when `reference_audio` is set. one of: `english`, `arabic`, `danish`, `german`, `greek`, `spanish`, `finnish`, `french`, `hebrew`, `hindi`, `italian`, `japanese` …; default `"english"` |
| `exaggeration` | number |  | Expressiveness and emotional intensity. 0.5 is neutral; extreme values may be unstable. default `0.5`; range 0.25–2 |
| `reference_audio` | string |  | Optional reference voice as an audio file or URL. When set, it replaces the default language voice; set `reference_audio_language` to the language of the text.  |
| `reference_audio_language` | string |  | Language to synthesize when `reference_audio` is set. Ignored otherwise. one of: `english`, `arabic`, `danish`, `german`, `greek`, `spanish`, `finnish`, `french`, `hebrew`, `hindi`, `italian`, `japanese` … |

## Details

Resemble AI Chatterbox Multilingual speaks up to 300 characters of text in 23 languages, with a default voice per language or a voice cloned from a reference clip.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `text` | string, required | — | Text to speak. |
| `language` | string | `english` | Text language and default voice; ignored when `reference_audio` is set. See the schema for supported values. |
| `reference_audio` | audio file or URL | — | Voice to clone; replaces the default language voice. |
| `reference_audio_language` | string | — | Language to speak when `reference_audio` is set. See the schema for supported values. |
| `exaggeration` | number 0.25–2 | 0.5 | 0.5 is neutral; higher is more expressive. |
| `seed` | integer | — | Fix it to reproduce a result. |

### Billing

$0.025 per 1,000 characters of input text, billed per character.

| Text | Price |
|---|---|
| 100 characters | $0.0025 |
| 300 characters | $0.0075 |

Failed runs are not charged.

### Prompting

- Write the text in the target language; the language setting does not translate.

### Also on SandBase

Related: [`resemble-ai/chatterbox/text-to-speech`](../text-to-speech.md), [`resemble-ai/chatterbox-hd/text-to-speech`](../../chatterbox-hd/text-to-speech.md).

---
Machine-readable: [`catalog/models/resemble-ai/chatterbox/text-to-speech/multilingual.json`](../../../../../catalog/models/resemble-ai/chatterbox/text-to-speech/multilingual.json) · Store page: https://www.sandbase.ai/model/resemble-ai/chatterbox/text-to-speech/multilingual
