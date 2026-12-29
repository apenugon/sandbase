# Mureka Song Edit API: pricing, parameters and code examples

`mureka/song/edit` · audio model · Mureka · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/mureka.md) · [Browse by type](../../../../docs/INDEX.md#audio) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mureka%2Fsong%2Fedit#inspect)

**Price:** $0.1 per run · **Modes:** async

Mureka Song Edit rewrites a selected time region of a Mureka song or uploaded audio with replacement lyrics.

## Pricing

- **$0.1 per run** (USD)
- Formula: `0.1`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Fedit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mureka%2Fsong%2Fedit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mureka/song/edit", "edit_end": 48440, "edit_start": 35800, "lyrics": "Dance along with me, under golden skies\nDance along with me, we will touch the sky", "song_id": "174557994680323"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mureka/song/edit', {'edit_end': 48440, 'edit_start': 35800, 'lyrics': 'Dance along with me, under golden skies\nDance along with me, we will touch the sky', 'song_id': '174557994680323'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mureka/song/edit", {
  "edit_end": 48440,
  "edit_start": 35800,
  "lyrics": "Dance along with me, under golden skies\nDance along with me, we will touch the sky",
  "song_id": "174557994680323"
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
	result, err := c.Run(ctx, "mureka/song/edit", sandbase.Params{
		"edit_end": 48440,
		"edit_start": 35800,
		"lyrics": "Dance along with me, under golden skies\nDance along with me, we will touch the sky",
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
| `lyrics` | string | yes | Replacement lyrics for the selected region, up to 3,000 characters.  |
| `song_id` | string |  | `song_id` returned by `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. Provide exactly one of `song_id` or `upload_audio_id`.  |
| `edit_end` | integer | yes | End of the region to rewrite, in milliseconds. The region must be at least 3 seconds (3000 ms) long. range 0– |
| `edit_start` | integer | yes | Start of the region to rewrite, in milliseconds. range 0– |
| `upload_audio_id` | string |  | ID returned by `mureka/files/upload` with purpose `audio`. Provide exactly one of `song_id` or `upload_audio_id`.  |

## Details

Mureka Song Edit replaces the vocals in one region (at least 3 seconds) of a Mureka song or uploaded audio with new lyrics.

### Fields

| Field | Type | Default | Notes |
|---|---|---|---|
| `song_id` | string | — | From `mureka/9.5/song`, `mureka/9/song` or `mureka/8/song`. One of `song_id` / `upload_audio_id`. |
| `upload_audio_id` | string | — | From `mureka/files/upload` (purpose `audio`). One of `song_id` / `upload_audio_id`. |
| `lyrics` | string, required, up to 3,000 chars | — | New lyrics for the region. |
| `edit_start` | integer (ms), required | — | Region start in milliseconds. |
| `edit_end` | integer (ms), required | — | Region end in milliseconds; region ≥ 3 s. |

### Output

- `url`: generated audio file.
- `song_id`: reusable ID for other Mureka models that accept `song_id`.
- `lyrics_sections`: timed lyric sections (times in milliseconds), when available.

### Billing

$0.10 per edited region. Each request returns one song.

| Request | Price |
|---|---|
| One edit | $0.10 |
| 10 edits | $1.00 |

Failed runs are not charged.

### Prompting

- Match the replacement lyrics to the length of the region you rewrite.

### Also on SandBase

Related: [`mureka/9.5/song`](../9.5/song.md), [`mureka/8/song/extend`](../8/song/extend.md).

---
Machine-readable: [`catalog/models/mureka/song/edit.json`](../../../../catalog/models/mureka/song/edit.json) · Store page: https://www.sandbase.ai/model/mureka/song/edit
