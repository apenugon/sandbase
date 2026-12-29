# Mureka Voice Clone API: pricing, parameters and code examples

`mureka/voice/clone` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fvoice%2Fclone#inspect)

**Price:** $3.5 per run · **Modes:** async

Mureka Voice Clone creates a reusable singing voice from a 15–30 second vocal recording and returns a vocal ID for Mureka song generation.

## Pricing

- **$3.5 per run** (USD)
- Formula: `3.5`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fvoice%2Fclone#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fvoice%2Fclone#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<audio>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/voice/clone", "audio": "<audio>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/voice/clone', {'audio': '<audio>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/voice/clone", {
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
	result, err := c.Run(ctx, "mureka/voice/clone", sandbase.Params{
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
| `audio` | string | yes | MP3 or M4A vocal sample file or URL, 15–30 seconds and smaller than 10 MB.  |
| `description` | string |  | Optional text describing the cloned voice, up to 1,024 characters.  |

## Details

Mureka Voice Clone turns a 15–30 second vocal sample into a `vocal_id` that the `vocal_id` field of `mureka/9.5/song`, `mureka/9/song` and `mureka/8/song` accepts.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | MP3/M4A vocal, 15–30 s, < 10 MB. |
| `description` | string, up to 1,024 chars | — | Note to identify the voice. |

### Output

- `vocal_id`: pass it as `vocal_id` to Mureka song models.
- `description`, `created_at`: voice details.

### Billing

$3.50 per cloned voice.

| Request | Price |
|---|---|
| One voice | $3.50 |

Failed runs are not charged.

### Prompting

- Use a clean solo vocal with no backing music.

### Also on SandBase

Related: [`mureka/9.5/song`](../9.5/song.md).

---
Machine-readable: [`catalog/models/mureka/voice/clone.json`](../../../../catalog/models/mureka/voice/clone.json) · Store page: https://www.sandbase.ai/model/mureka/voice/clone
