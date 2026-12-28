# YouTube New Music Releases API: pricing, parameters and code examples

`youtube/music-new-releases` · data API · YouTube · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/youtube.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=youtube%2Fmusic-new-releases#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent music albums, singles, and curated playlists from YouTube Music with an optional result limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fmusic-new-releases#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=youtube%2Fmusic-new-releases#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "youtube/music-new-releases"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('youtube/music-new-releases', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("youtube/music-new-releases", {});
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
	result, err := c.Run(ctx, "youtube/music-new-releases", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/youtube/music-new-releases` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves the latest music albums, singles, and featured mixes from YouTube Music. It returns item metadata including artist IDs, release types, titles, and playlist URLs. An optional limit parameter controls the number of records returned.

### Use cases

- Track newly added albums and singles across YouTube Music.
- Populate music discovery feeds with current curated release playlists.
- Collect artist identifiers and playlist URLs for upcoming catalog analysis.
- Monitor release distributions across sections such as Featured or Albums & singles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/youtube/music-new-releases" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "music_new_releases",
  "count": 49,
  "platform": "youtube",
  "results": [
    {
      "id": "RDTMAK5uy_lr0LWzGrq6FU9GIxWvFHTRPQD2LHMqlFA",
      "platform": "youtube",
      "playlist_id": "RDTMAK5uy_lr0LWzGrq6FU9GIxWvFHTRPQD2LHMqlFA",
      "section": "Featured",
      "subtitle": "Mix • YouTube Music",
      "thumbnail_url": "https://music.youtube.com/image/mixart?r=ENgEGNgEMh0IBxoNL2cvMTF2andwMWpsdxoKL20vMF9wOHBkeWIICgYKBAoCZW4",
      "title": "New Release Mix",
      "type": "playlist",
      "url": "https://music.youtube.com/playlist?list=RDTMAK5uy_lr0LWzGrq6FU9GIxWvFHTRPQD2LHMqlFA"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of results returned in the response. |
| `results[].title` | The title of the release or playlist. |
| `results[].type` | The release classification, such as album or playlist. |
| `results[].section` | The category grouping on YouTube Music, such as Featured or Albums & singles. |
| `results[].author_name` | The name of the artist associated with the release. |
| `results[].author_id` | The unique YouTube channel identifier of the artist. |
| `results[].playlist_id` | The unique identifier for the album or mix playlist. |
| `results[].url` | The direct YouTube Music web link for the playlist. |

### Notes

- Provide a positive integer for limit to restrict the maximum number of items returned.
- Omitting the limit parameter returns all available items found in the current new releases feed.
- Artist details such as author_name and author_id are absent on generic curated mix playlists.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/youtube/music-new-releases.json`](../../../catalog/models/youtube/music-new-releases.json) · Store page: https://www.sandbase.ai/model/youtube/music-new-releases
