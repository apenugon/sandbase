# Particle Podcasts Transcript API: pricing, parameters and code examples

`particle/podcasts-transcript` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/particle.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=particle%2Fpodcasts-transcript#inspect)

**Price:** about $0.03 per call · **Modes:** sync

Use to read a whole episode rather than the excerpt a search returned.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-transcript#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=particle%2Fpodcasts-transcript#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-transcript", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-transcript', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("particle/podcasts-transcript", {
  "id": "3YghED6frj1YbGrSP9GfGl"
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
	result, err := c.Run(ctx, "particle/podcasts-transcript", sandbase.Params{
		"id": "3YghED6frj1YbGrSP9GfGl",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/particle/podcasts-transcript` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `end` | number |  | Clip to lines ending by this offset in seconds.  |
| `start` | number |  | Clip to lines starting at this offset in seconds.  |
| `format` | string |  | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape.  |
| `speaker` | string |  | Only lines from this speaker: a full or partial name, case-insensitive, or an entity id or slug.  |

## Details

This API retrieves the full audio transcript for a specific podcast episode using its unique episode ID. Depending on the requested format, it returns ordered, speaker-attributed dialogue lines along with episode metadata, or raw text and SubRip (SRT) subtitles. Optional parameters allow filtering the dialogue by speaker name and bounding it within start and end timestamps.

### Use cases

- Displaying an interactive, speaker-labeled transcript synchronized with podcast audio playback.
- Extracting all lines spoken by a specific guest or advertiser across an entire episode.
- Generating timed SubRip (.srt) subtitle files for video podcasts or clip distribution.
- Indexing complete spoken episode content for full-text keyword search and archival storage.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-transcript" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `format` | string | No | Output format: dialogue (speaker-attributed JSON lines, the shape described here), text (Speaker: text lines), or srt (SubRip). The text and srt bodies are not the lines shape. |
| `speaker` | string | No | Only lines from this speaker: a full or partial name, case-insensitive, or an entity id or slug. |
| `start` | number | No | Clip to lines starting at this offset in seconds. |
| `end` | number | No | Clip to lines ending by this offset in seconds. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "duration_seconds": 1211.924897958,
  "episode_id": "3YghED6frj1YbGrSP9GfGl",
  "language": "en",
  "lines": [
    {
      "end_seconds": 3.714,
      "number": 1,
      "role": "ADVERTISER",
      "speaker": "speaker_0",
      "start_seconds": 0.091,
      "text": "Before the season even kicks off, soccer fans are already making predictions."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `duration_seconds` | The total duration of the podcast episode in seconds. |
| `episode_id` | The unique identifier of the podcast episode. |
| `language` | The language code of the spoken transcript (e.g., 'en'). |
| `lines[]` | The ordered list of transcribed dialogue lines for the episode. |
| `lines[].number` | The 1-based sequential line number of the spoken dialogue block. |
| `lines[].role` | The classified role of the speaker, such as 'ADVERTISER'. |
| `lines[].speaker` | The identifier or label assigned to the speaker for this line. |
| `lines[].start_seconds` | The audio playback offset where this line starts, in seconds. |
| `lines[].end_seconds` | The audio playback offset where this line ends, in seconds. |
| `lines[].text` | The transcribed speech text corresponding to this line segment. |

### Notes

- The 'id' parameter must be an episode slug or ID, not a show or podcast slug.
- Requesting 'text' or 'srt' via the 'format' parameter returns a plain body rather than the JSON dialogue lines object structure.
- For extracting a single segment or a brief snippet instead of the full episode transcript, use [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript) or [particle/podcasts-transcript-preview](/apis/particle/podcasts-transcript-preview).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-transcript.json`](../../../catalog/models/particle/podcasts-transcript.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-transcript
