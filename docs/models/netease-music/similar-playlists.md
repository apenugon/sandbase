# NetEase Cloud Music Song Recommended Playlists API: pricing, parameters and code examples

`netease-music/similar-playlists` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fsimilar-playlists#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List public playlists recommended by NetEase Cloud Music for a target song ID or URL. Returns playlist metadata such as title, curator details, play counts, and category tags.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsimilar-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fsimilar-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/similar-playlists", "song_id": "186016"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/similar-playlists', {'song_id': '186016'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/similar-playlists", {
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
	result, err := c.Run(ctx, "netease-music/similar-playlists", sandbase.Params{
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

Same call via the path form: `POST /v1/api/netease-music/similar-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `song_id` | string | yes | NetEase Cloud Music song ID, such as 186016, or the song's link.  |

## Details

This endpoint returns public playlists associated with or recommended for a specific NetEase Cloud Music song. It requires a track ID or song URL as input. The response provides playlist metrics including play counts, bookmark counts, track totals, and tags.

### Use cases

- Discovering community playlists that feature a specific song.
- Analyzing music genres and tags linked to a particular track.
- Measuring audience engagement through playlist play counts and bookmarks.
- Recommending related track collections to music app users.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/similar-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"song_id": "186016"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `song_id` | string | Yes | NetEase Cloud Music song ID, such as 186016, or the song's link. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "similar_playlists",
  "count": 3,
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 44,
      "collected_at": "2026-12-27T09:05:02+00:00",
      "cover_url": "https://p2.music.126.net/uCdvMIeu8BKhglndx0cRSQ==/109951168831553966.jpg",
      "creator_id": "442469964",
      "creator_name": "我心情有点好ouo",
      "description": "huangyeyedeerduo～",
      "id": "5207727948",
      "platform": "netease_music",
      "play_count": 241922,
      "rank": 1,
      "tags": [
        "华语"
      ],
      "title": "谁能预知爱的花期",
      "track_count": 3057,
      "updated_at": "2026-12-08T03:46:05+00:00",
      "url": "https://music.163.com/#/playlist?id=5207727948"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of playlists returned in the response. |
| `results[].id` | Unique identifier of the recommended playlist. |
| `results[].title` | Name of the playlist. |
| `results[].creator_name` | Display name of the user who curated the playlist. |
| `results[].play_count` | Total number of plays recorded for the playlist. |
| `results[].track_count` | Number of tracks included in the playlist. |
| `results[].tags[]` | Genre and style labels assigned to the playlist. |
| `results[].url` | Web link to view the playlist on NetEase Cloud Music. |

### Notes

- The song_id parameter accepts either a raw numeric identifier (such as 186016) or a full song link.
- A standard call typically returns up to 3 recommended playlists.
- Setting the limit parameter restricts the response length to the specified number but does not fetch additional items beyond the default set.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/similar-playlists.json`](../../../catalog/models/netease-music/similar-playlists.json) · Store page: https://www.sandbase.ai/model/netease-music/similar-playlists
