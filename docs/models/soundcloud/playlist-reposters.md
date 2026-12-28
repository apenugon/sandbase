# SoundCloud Playlist Reposters API: pricing, parameters and code examples

`soundcloud/playlist-reposters` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fplaylist-reposters#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List SoundCloud accounts that reposted a specific playlist or album, ordered from most recent to oldest. Takes a playlist identifier and an optional page token.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fplaylist-reposters#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fplaylist-reposters#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/playlist-reposters", "playlist_id": "801471273"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/playlist-reposters', {'playlist_id': '801471273'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/playlist-reposters", {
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
	result, err := c.Run(ctx, "soundcloud/playlist-reposters", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/playlist-reposters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `playlist_id` | string | yes | The numeric ID of a playlist or album, the id on search_playlists, search_albums or artist_playlists rows.  |

## Details

This endpoint returns user profiles that reposted a specific playlist or album on SoundCloud. It requires the numeric playlist identifier and returns up to 20 profiles per page. Pagination continues by supplying the token from the previous response.

### Use cases

- Identify influential accounts that amplify a specific playlist or album.
- Track recent audience engagement and repost distribution for music curation sets.
- Analyze follower counts and profile metrics of users sharing your releases.
- Discover active listeners who curate music within the same genre.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/playlist-reposters" \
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
  "action": "playlist_reposters",
  "count": 20,
  "next_page_token": "pt1.j1yzcK-_4YUZm3Na-R_uA7QuSPIq2L8XiuyUhQZ_Dy5GfaSHZZh6kiswoE8aqqISQe8ejm25KkZaypi2IDCKG6QlE2Jqrpzw5uXDQKq5B37wBAMxI7Nq9z0LWT7bt-W0BE8IntcXIb1qxhj-ZDfPZK-BW...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "avatar_url": "https://i1.sndcdn.com/avatars-4s3ia94Zfcy4xF1F-izY5hg-large.jpg",
      "bio": "Techno ♡\nDarktechno ♡\nHardtechno ♡\nAcidtechno♡",
      "follower_count": 142,
      "following_count": 1592,
      "id": "1596726324",
      "is_pro": true,
      "is_verified": false,
      "like_count": 3327,
      "platform": "soundcloud",
      "playlist_count": 36,
      "track_count": 0,
      "url": "https://soundcloud.com/hecktopascal",
      "username": "𝕯𝖊𝖗𝕳𝖊𝖎𝖘𝖊𝖂𝖆𝖎"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of reposting profiles returned in the current response page. |
| `next_page_token` | Cursor token passed back as page_token to fetch the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of reposters are available. |
| `results[].id` | Unique numeric identifier for the SoundCloud user. |
| `results[].username` | Display name of the user who reposted the playlist. |
| `results[].url` | Direct link to the reposter's SoundCloud profile. |
| `results[].follower_count` | Total count of accounts following this user. |
| `results[].is_pro` | Specifies whether the user holds a paid SoundCloud Pro subscription. |
| `results[].is_verified` | Indicates if the account has an official verification badge. |

### Notes

- Requires a valid numeric playlist_id string as input.
- Returns up to 20 profiles per page sorted in reverse chronological order.
- Omit page_token on the first call, then pass next_page_token for subsequent requests until absent.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/playlist-reposters.json`](../../../catalog/models/soundcloud/playlist-reposters.json) · Store page: https://www.sandbase.ai/model/soundcloud/playlist-reposters
