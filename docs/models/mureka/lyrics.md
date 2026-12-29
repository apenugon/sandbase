# Mureka Lyrics Generation API: pricing, parameters and code examples

`mureka/lyrics` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mureka.md) · [Browse by type](../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Flyrics#inspect)

**Price:** $0.009 per run · **Modes:** async

Mureka Lyrics Generation writes a song title and complete structured lyrics from a topic, theme or title.

## Pricing

- **$0.009 per run** (USD)
- Formula: `0.009`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Flyrics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Flyrics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/lyrics", "prompt": "Embrace of Night"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/lyrics', {'prompt': 'Embrace of Night'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/lyrics", {
  "prompt": "Embrace of Night"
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
	result, err := c.Run(ctx, "mureka/lyrics", sandbase.Params{
		"prompt": "Embrace of Night",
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
| `prompt` | string | yes | Topic, theme or title to write the lyrics about.  |

## Details

Mureka Lyrics Generation writes a title and full song lyrics with section labels from a short prompt; the output can go straight into the `lyrics` field of Mureka song models.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `prompt` | string, required | — | Topic, theme or title. |

### Output

- `lyrics`: generated lyrics with section labels.
- `title`: generated song title.

### Billing

$0.009 per set of lyrics.

| Request | Price |
|---|---|
| One request | $0.009 |
| 100 requests | $0.90 |

Failed runs are not charged.

### Prompting

- A short theme or title works; add mood or story details to steer the words.

### Also on SandBase

Related: [`mureka/lyrics/extend`](lyrics/extend.md), [`mureka/9.5/song`](9.5/song.md).

---
Machine-readable: [`catalog/models/mureka/lyrics.json`](../../../catalog/models/mureka/lyrics.json) · Store page: https://www.sandbase.ai/model/mureka/lyrics
