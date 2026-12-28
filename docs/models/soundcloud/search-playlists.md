# SoundCloud Playlist Search API: pricing, parameters and code examples

`soundcloud/search-playlists` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fsearch-playlists#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search playlists and audio sets on SoundCloud using keyword queries. Returns playlist metadata including track counts, engagement stats, genre, and curator details.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/search-playlists", "keyword": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/search-playlists', {'keyword': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/search-playlists", {
  "keyword": "coffee"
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
	result, err := c.Run(ctx, "soundcloud/search-playlists", sandbase.Params{
		"keyword": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/search-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `keyword` | string | yes | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves SoundCloud playlists matching a given search query keyword. It returns details such as playlist titles, URLs, artwork, track totals, duration, and artist verification status. Users supply a search keyword along with optional limit and pagination parameters.

### Use cases

- Discover thematic music sets based on specific moods, genres, or keywords.
- Analyze engagement metrics such as likes and reposts across popular curated playlists.
- Find relevant audio collections to embed into external media applications.
- Track playlist curation trends and prolific curator accounts within particular music genres.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/search-playlists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist action, this parameter serves as a fallback search term only when a full /sets/ URL is missing, which does not guarantee an exact playlist match. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_playlists",
  "count": 20,
  "next_page_token": "pt1.FaAEBlcJVxpp0HeOozmNI9j4wzz98lbO2xDC3j_kv_k3BrAHFOwUXWIkHXA9zJ0HBQVnYPIjqnZ4vEbPS99CLlZ1wvEES_mJEK7e9_yC67Ba-bKdMDTniODZs0ebC7T32O2rNZc8RXFwF37feA8HsGiOI...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_name": "Relax Cafe Music BGM",
      "artist_url": "https://soundcloud.com/relaxcafemusic",
      "artist_verified": false,
      "artwork_url": "https://i1.sndcdn.com/artworks-0VmDyPGZZtE1mpcz-t8vvBw-large.jpg",
      "duration_sec": 73959,
      "duration_seconds": 73959,
      "genre": "Jazz & Blues",
      "id": "1589968831",
      "is_album": false,
      "like_count": 14408,
      "platform": "soundcloud",
      "posted_at": "2023-03-24T18:42:10+00:00",
      "repost_count": 339,
      "text": "Create a laid-back atmosphere with this playlist featuring mellow jazz tracks perfect for a weekend of relaxation and productivity.",
      "title": "Coffee Jazz",
      "track_count": 432,
      "url": "https://soundcloud.com/relaxcafemusic/sets/coffee-jazz"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Title of the playlist. |
| `results[].artist_name` | Display name of the user who uploaded the playlist. |
| `results[].track_count` | Total number of audio tracks included in the playlist. |
| `results[].duration_seconds` | Total length of all tracks in the playlist in seconds. |
| `results[].like_count` | Number of likes the playlist has received. |
| `results[].repost_count` | Number of times users reposted the playlist. |
| `results[].text` | Description or accompanying text for the playlist, which may be absent. |
| `results[].artist_verified` | Boolean flag indicating whether the artist profile is verified, which may be absent. |
| `next_page_token` | Token string used to fetch the subsequent page of results. |

### Notes

- The limit parameter accepts integers between 1 and 50, with a default of 20.
- To advance through pages, supply the next_page_token string into the page_token parameter while keeping all other parameters identical.
- Page tokens remain valid for 24 hours, and the final page contains no next_page_token.
- Fields such as text and artist_verified can be missing from individual result items.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/search-playlists.json`](../../../catalog/models/soundcloud/search-playlists.json) · Store page: https://www.sandbase.ai/model/soundcloud/search-playlists
