# Mureka 8 Song Extend API: pricing, parameters and code examples

`mureka/8/song/extend` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../docs/platforms/mureka.md) · [Browse by type](../../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2F8%2Fsong%2Fextend#inspect)

**Price:** $0.1 per run · **Modes:** async

Mureka 8 Song Extend lengthens a Mureka song or uploaded audio from a chosen timestamp with new lyrics, adding to the end or the beginning.

## Pricing

- **$0.1 per run** (USD)
- Formula: `0.10`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2F8%2Fsong%2Fextend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2F8%2Fsong%2Fextend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/8/song/extend", "extend_at": 120000, "extend_type": "tail", "lyrics": "[Bridge]\nWhen the evening comes and the colors fade\n[Chorus]\nSing along with me, we will learn to fly", "song_id": "174557994680323"}'
```

**Python** ([sdk/python](../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/8/song/extend', {'extend_at': 120000, 'extend_type': 'tail', 'lyrics': '[Bridge]\nWhen the evening comes and the colors fade\n[Chorus]\nSing along with me, we will learn to fly', 'song_id': '174557994680323'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/8/song/extend", {
  "extend_at": 120000,
  "extend_type": "tail",
  "lyrics": "[Bridge]\nWhen the evening comes and the colors fade\n[Chorus]\nSing along with me, we will learn to fly",
  "song_id": "174557994680323"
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
	result, err := c.Run(ctx, "mureka/8/song/extend", sandbase.Params{
		"extend_at": 120000,
		"extend_type": "tail",
		"lyrics": "[Bridge]\nWhen the evening comes and the colors fade\n[Chorus]\nSing along with me, we will learn to fly",
		"song_id": "174557994680323",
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
| `lyrics` | string | yes | Lyrics for the extended section, up to 3,000 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id` or `upload_audio_id`.  |
| `extend_at` | integer | yes | Timestamp in milliseconds where the extension begins. range 0– |
| `extend_type` | string |  | Direction of extension: `tail` appends after `extend_at`, `head` prepends before it. one of: `tail`, `head`; default `"tail"` |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id` or `upload_audio_id`.  |

## Details

Mureka 8 Song Extend continues a song from `extend_at` with new lyrics, either after it (`tail`) or before it (`head`).

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One of `song_id` / `upload_audio_id`. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One of `song_id` / `upload_audio_id`. |
| `lyrics` | string, required, up to 3,000 chars | — | Lyrics for the new section. |
| `extend_at` | integer (ms), required | — | Extension point in milliseconds. |
| `extend_type` | `tail` / `head` | `tail` | Append (`tail`) or prepend (`head`). |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.10 per extension. Each request returns one result.

| Request | Price |
|---|---|
| One extension | $0.10 |
| 10 extensions | $1.00 |

Failed runs are not charged.

### Prompting

- Write lyrics that continue naturally from the point you extend.

### Also on SandBase

Related: [`mureka/song/edit`](../../song/edit.md).

---
Machine-readable: [`catalog/models/mureka/8/song/extend.json`](../../../../../catalog/models/mureka/8/song/extend.json) · Store page: https://www.sandbase.ai/model/mureka/8/song/extend
