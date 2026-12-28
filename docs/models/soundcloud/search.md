# SoundCloud Track Search API: pricing, parameters and code examples

`soundcloud/search` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fsearch#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search tracks on SoundCloud by keyword to retrieve audio metadata, engagement metrics, and artist information.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/search", "keyword": "ambient piano"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/search', {'keyword': 'ambient piano'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/search", {
  "keyword": "ambient piano"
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
	result, err := c.Run(ctx, "soundcloud/search", sandbase.Params{
		"keyword": "ambient piano",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns SoundCloud tracks matching a specified query string. Responses provide track titles, stream metrics like play and like counts, audio durations, and artist profile details. Requests require a keyword and accept optional parameters for result limits and pagination.

### Use cases

- Discover music tracks and audio recordings matching specific keywords or titles.
- Monitor track performance metrics such as play counts, likes, and reposts.
- Find relevant artist profiles and follower counts associated with specific audio queries.
- Aggregate audio metadata including durations, genre tags, and artwork URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "ambient piano"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the target query string used to discover tracks via search, artists via search_users, or sets via search_playlists. Although shared across endpoints, each action yields distinct entity types. On the playlist action, this parameter serves as a fallback search term only when a full /sets/ URL is missing, which does not guarantee an exact playlist match. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 20,
  "next_page_token": "pt1.0rJntQlWyotgfQIAf8u_HVIJwy9iZGGSW-VW3uiwXCT0Iqv5mMNHlH4s4Q1OkCI7F_Lx48cLsiNjO_gGtVgnI8yFE6EEdyLzgu42EGkDlFosHIZIb4YVDdLdIWxNHg-7UxdD-3eBagkVz2hyS-xxrzVzM...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_avatar_url": "https://i1.sndcdn.com/avatars-000583337283-1usned-large.jpg",
      "artist_follower_count": 58046,
      "artist_name": "Ambient",
      "artist_url": "https://soundcloud.com/ambientmusicalgenre",
      "artist_verified": false,
      "artwork_url": "https://i1.sndcdn.com/artworks-Q6zUENkFLRjlrWa7-Ji7q8w-large.jpg",
      "comment_count": 4,
      "download_count": 0,
      "duration_sec": 202,
      "duration_seconds": 202,
      "genre": "Ambient",
      "id": "1766135160",
      "license": "all-rights-reserved",
      "like_count": 37,
      "platform": "soundcloud",
      "play_count": 1830,
      "posted_at": "2024-03-05T19:06:52+00:00",
      "repost_count": 4,
      "tags": [
        "Classical"
      ],
      "text": "🎇 Bliss in Chaos.\n🎧 Stream: https://open.spotify.com/track/5TaBEN8vARmiaPrteQmqpy\n🌆 Spotify Ambient Playlist: http://bit.ly/AmbientSpotify\n\n🎊 Subscribe to Am...",
      "title": "Good Lee - Bliss in Chaos (Piano Edit)",
      "url": "https://soundcloud.com/ambientmusicalgenre/good-lee-bliss-in-chaos-piano-edit"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the track. |
| `results[].title` | The title of the audio track. |
| `results[].artist_name` | The name of the artist who uploaded the track. |
| `results[].duration_seconds` | The length of the audio track in seconds. |
| `results[].play_count` | The total number of times the track has been played. |
| `results[].like_count` | The total number of likes received by the track. |
| `results[].genre` | The genre label assigned to the track. |
| `results[].tags` | The list of descriptive keywords associated with the track. |
| `next_page_token` | The cursor string used to fetch the next page of results. |

### Notes

- Set limit between 1 and 100 to adjust the number of tracks returned per call, with a default of 20.
- Pass next_page_token into page_token to retrieve subsequent pages with identical query parameters.
- Tokens stay valid for 24 hours, and the final page omits next_page_token.
- Optional attributes like text, genre, tags, and artist verification status may be missing on certain tracks.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/search.json`](../../../catalog/models/soundcloud/search.json) · Store page: https://www.sandbase.ai/model/soundcloud/search
