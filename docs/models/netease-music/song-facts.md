# NetEase Cloud Music Song Facts API: pricing, parameters and code examples

`netease-music/song-facts` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fsong-facts#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve encyclopedia metadata, genre classifications, mood tags, and favorite counts for a track using its NetEase Cloud Music song ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsong-facts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsong-facts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/song-facts", "song_id": "186016"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/song-facts', {'song_id': '186016'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/song-facts", {
  "song_id": "186016"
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
	result, err := c.Run(ctx, "netease-music/song-facts", sandbase.Params{
		"song_id": "186016",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/song-facts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `song_id` | string | yes | NetEase Cloud Music song ID, such as 186016, or the song's link.  |

## Details

This endpoint returns encyclopedia facts for a specific song on NetEase Cloud Music, including user favorite counts, genres, mood tags, and related tracks. Provide either a numeric song ID or a full track URL in the request body. Results contain both standardized metadata fields and categorized fact groups.

### Use cases

- Analyze musical styles and mood tags to classify catalog tracks.
- Track song favorite totals over time to measure listener popularity.
- Discover similar tracks and related playlists for recommendation engines.
- Extract language and genre attributes for music information retrieval systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/song-facts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"song_id": "186016"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `song_id` | string | Yes | NetEase Cloud Music song ID, such as 186016, or the song's link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "song_facts",
  "platform": "netease_music",
  "results": {
    "collected_at": "2026-12-27T09:05:05+00:00",
    "fact_groups": [
      {
        "code": "SONG_PLAY_ABOUT_SONG_BASIC",
        "items": [
          {
            "label": "曲风",
            "values": [
              "流行-华语流行"
            ]
          }
        ],
        "title": "音乐百科"
      }
    ],
    "heart_count": 6845728,
    "heart_count_text": "100w+",
    "id": "186016",
    "platform": "netease_music",
    "styles": [
      "流行-华语流行"
    ],
    "tags": [
      "思念"
    ],
    "url": "https://music.163.com/#/song?id=186016"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the track on NetEase Cloud Music. |
| `results.heart_count` | Total count of users who favorited or saved the track. |
| `results.heart_count_text` | Short formatted string of the total favorite count. |
| `results.styles[]` | Musical genres or styles assigned to the song. |
| `results.tags[]` | Mood, theme, or descriptive recommendation tags for the song. |
| `results.fact_groups[].title` | Title of the encyclopedia category section. |
| `results.fact_groups[].items[].label` | Name of the specific metadata attribute within a fact group. |
| `results.fact_groups[].items[].values[]` | Values listed under the corresponding metadata attribute label. |
| `results.url` | Direct URL link to the song page on the platform. |
| `results.collected_at` | ISO 8601 timestamp recording when the track data was retrieved. |

### Notes

- The song_id parameter accepts either a numeric track ID or a standard NetEase Cloud Music track URL.
- Returned sections inside fact_groups vary depending on the metadata available for each song.
- The endpoint processes one track per request and does not use pagination.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/song-facts.json`](../../../catalog/models/netease-music/song-facts.json) · Store page: https://www.sandbase.ai/model/netease-music/song-facts
