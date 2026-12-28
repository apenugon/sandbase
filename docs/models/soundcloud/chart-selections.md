# SoundCloud Chart Selections API: pricing, parameters and code examples

`soundcloud/chart-selections` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fchart-selections#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List curated playlist groups featured on the SoundCloud Charts page, including category titles, playlist links, and track counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fchart-selections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fchart-selections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/chart-selections"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/chart-selections', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/chart-selections", {});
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
	result, err := c.Run(ctx, "soundcloud/chart-selections", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/chart-selections` with the body above minus `model`.

## Details

This endpoint returns the curated groups of playlists featured on SoundCloud's Charts section, such as emerging artist showcases and trending genres. Each group provides playlist details including URLs, track totals, and artwork images. The request body takes no parameters.

### Use cases

- Monitor featured playlist categories displayed across SoundCloud's charts.
- Collect direct links and IDs for trending genre-specific playlists.
- Identify emerging artist selections highlighted by SoundCloud curators.
- Feed current chart playlist metadata into external music discovery tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/chart-selections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "chart_selections",
  "count": 3,
  "platform": "soundcloud",
  "results": [
    {
      "collected_at": "2026-12-27T18:16:51+00:00",
      "id": "soundcloud:selections:buzzing",
      "platform": "soundcloud",
      "playlist_count": 8,
      "playlists": [
        {
          "artwork_url": "https://i1.sndcdn.com/artworks-gNN73XjhH3RTWrgL-Fr7suQ-large.jpg",
          "id": "1988906940",
          "title": "Buzzing Mexico",
          "track_count": 49,
          "url": "https://soundcloud.com/buzzing-playlists/sets/buzzing-mexico"
        }
      ],
      "rank": 1,
      "title": "Artists to watch out for"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of chart selection categories returned. |
| `results[].id` | Unique identifier for the chart selection group. |
| `results[].title` | Name of the chart selection category. |
| `results[].rank` | Display order rank of the category on the Charts page. |
| `results[].playlist_count` | Number of playlists contained within the category. |
| `results[].playlists[].id` | Unique identifier for the playlist. |
| `results[].playlists[].title` | Title of the playlist. |
| `results[].playlists[].url` | Web URL pointing to the playlist on SoundCloud. |
| `results[].playlists[].track_count` | Total number of tracks in the playlist. |
| `results[].playlists[].artwork_url` | Image URL for the playlist cover artwork. |

### Notes

- No request parameters are required; supply an empty JSON object.
- Track counts and artwork URLs are not present for system-generated genre sets.
- Categories are ordered sequentially according to the rank field.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/chart-selections.json`](../../../catalog/models/soundcloud/chart-selections.json) · Store page: https://www.sandbase.ai/model/soundcloud/chart-selections
