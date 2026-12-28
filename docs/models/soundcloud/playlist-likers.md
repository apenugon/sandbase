# SoundCloud Playlist Likers API: pricing, parameters and code examples

`soundcloud/playlist-likers` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fplaylist-likers#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List accounts that liked a specific SoundCloud playlist or album, ordered from most recent to oldest. Requires a numeric playlist ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fplaylist-likers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fplaylist-likers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/playlist-likers", "playlist_id": "801471273"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/playlist-likers', {'playlist_id': '801471273'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/playlist-likers", {
  "playlist_id": "801471273"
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
	result, err := c.Run(ctx, "soundcloud/playlist-likers", sandbase.Params{
		"playlist_id": "801471273",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/playlist-likers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `playlist_id` | string | yes | The numeric ID of a playlist or album, the id on search_playlists, search_albums or artist_playlists rows.  |

## Details

Returns user profiles that liked a target SoundCloud playlist or album, sorted from most recent to oldest. It requires the numeric playlist identifier to fetch liker details, profile counts, and avatar links. Pagination tokens provide navigation through 20 results per request.

### Use cases

- Identify active listeners and audience segments engaging with a specific album.
- Monitor engagement patterns on curated playlists over time.
- Inspect follower counts and activity levels of playlist fans for outreach opportunities.
- Audit likes on a playlist to evaluate listener authenticity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/playlist-likers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"playlist_id": "801471273"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `playlist_id` | string | Yes | The numeric ID of a playlist or album, the id on search_playlists, search_albums or artist_playlists rows. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "playlist_likers",
  "count": 20,
  "next_page_token": "pt1.832-fn8Xl5qO-_7ep518wVT0VW7hRn43OxGtAUIkQba3_3pCSu1pfzRWORzALkFSD8fWAAvxzlfBDtSPYV9_YfZNE8Eqj_gQY8cOGXbae6UyfZzELNRBf4JE__gTVluSRokudu4gj6uvArkD5YKPuuf_p...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "avatar_url": "https://i1.sndcdn.com/avatars-0Cz5pRm8OoZUskV8-l0xzZQ-large.jpg",
      "follower_count": 21,
      "following_count": 267,
      "id": "117523304",
      "is_pro": false,
      "is_verified": false,
      "like_count": 636,
      "platform": "soundcloud",
      "playlist_count": 89,
      "track_count": 0,
      "url": "https://soundcloud.com/zerihun-mesh",
      "username": "Zerihun-bekele Meshesha"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of liker accounts returned in the current page. |
| `next_page_token` | A string token to pass as page_token to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of liker accounts are available. |
| `results[].id` | The unique numeric ID of the user account that liked the playlist. |
| `results[].username` | The display name of the account. |
| `results[].url` | The direct web address to the account's SoundCloud profile. |
| `results[].follower_count` | The total number of users following this account. |
| `results[].like_count` | The total number of tracks and playlists this user has liked. |
| `results[].is_verified` | Whether the user account has a verified status badge. |

### Notes

- Supply the numeric playlist ID as a string in playlist_id.
- Results include up to 20 profiles per page, ordered from most recent liker to oldest.
- Omit page_token on the first call, then pass next_page_token without altering playlist_id to fetch subsequent pages.
- The final page of results omits the next_page_token field.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/playlist-likers.json`](../../../catalog/models/soundcloud/playlist-likers.json) · Store page: https://www.sandbase.ai/model/soundcloud/playlist-likers
