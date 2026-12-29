# Mureka Song Description API: pricing, parameters and code examples

`mureka/song/describe` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Fdescribe#inspect)

**Price:** $0.1 per run · **Modes:** async

Mureka Song Description analyzes a song and returns a written description with its instruments, genres and descriptive tags.

## Pricing

- **$0.1 per run** (USD)
- Formula: `0.1`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Fdescribe#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Fdescribe#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/describe", "audio": "https://static.sandbase.ai/examples/6b2cb3a4-2e64-42d8-8521-b3e2a7456913/input/3d58da9a-88b9-42a7-8128-28afdd549d60.mp3"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/describe', {'audio': 'https://static.sandbase.ai/examples/6b2cb3a4-2e64-42d8-8521-b3e2a7456913/input/3d58da9a-88b9-42a7-8128-28afdd549d60.mp3'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/song/describe", {
  "audio": "https://static.sandbase.ai/examples/6b2cb3a4-2e64-42d8-8521-b3e2a7456913/input/3d58da9a-88b9-42a7-8128-28afdd549d60.mp3"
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
	result, err := c.Run(ctx, "mureka/song/describe", sandbase.Params{
		"audio": "https://static.sandbase.ai/examples/6b2cb3a4-2e64-42d8-8521-b3e2a7456913/input/3d58da9a-88b9-42a7-8128-28afdd549d60.mp3",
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
| `audio` | string | yes | MP3 or M4A song file or URL to analyze, up to 10 MB.  |

## Details

Mureka Song Description listens to an MP3 or M4A song (up to 10 MB) and returns a description, instruments, genres and tags.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `audio` | audio file or URL, required | — | MP3 or M4A, up to 10 MB. |

### Output

- `description`: written description.
- `instruments`, `genres`, `tags`: lists of strings.

### Billing

$0.10 per analyzed song.

| Request | Price |
|---|---|
| One song | $0.10 |
| 10 songs | $1.00 |

Failed runs are not charged.

### Also on SandBase

Related: [`mureka/song/recognize`](recognize.md), [`mureka/song/transcribe`](transcribe.md).

---
Machine-readable: [`catalog/models/mureka/song/describe.json`](../../../../catalog/models/mureka/song/describe.json) · Store page: https://www.sandbase.ai/model/mureka/song/describe
