# Mureka Lyrics Extension API: pricing, parameters and code examples

`mureka/lyrics/extend` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Flyrics%2Fextend#inspect)

**Price:** $0.002 per run · **Modes:** async

Mureka Lyrics Extension continues existing song lyrics while keeping their theme, structure and section labels.

## Pricing

- **$0.002 per run** (USD)
- Formula: `0.002`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Flyrics%2Fextend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Flyrics%2Fextend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/lyrics/extend", "lyrics": "[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/lyrics/extend', {'lyrics': '[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/lyrics/extend", {
  "lyrics": "[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown"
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
	result, err := c.Run(ctx, "mureka/lyrics/extend", sandbase.Params{
		"lyrics": "[Verse]\n In the stormy night, I wander alone\nLost in the rain, feeling like I have been thrown",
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
| `lyrics` | string | yes | Existing lyrics to continue from, including any section labels such as [Verse] or [Chorus].  |

## Details

Mureka Lyrics Extension continues lyrics you already have, keeping their theme and section structure.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `lyrics` | string, required | — | Lyrics to continue, with section labels. |

### Output

- `lyrics`: the extended lyrics.

### Billing

$0.002 per extension.

| Request | Price |
|---|---|
| One request | $0.002 |
| 100 requests | $0.20 |

Failed runs are not charged.

### Prompting

- Keep section labels in the input so the continuation follows the same structure.

### Also on SandBase

Related: [`mureka/lyrics`](../lyrics.md), [`mureka/9.5/song`](../9.5/song.md).

---
Machine-readable: [`catalog/models/mureka/lyrics/extend.json`](../../../../catalog/models/mureka/lyrics/extend.json) · Store page: https://www.sandbase.ai/model/mureka/lyrics/extend
