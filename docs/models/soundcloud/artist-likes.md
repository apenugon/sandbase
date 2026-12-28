# SoundCloud Liked Tracks and Playlists API: pricing, parameters and code examples

`soundcloud/artist-likes` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-likes#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List tracks and playlists liked by a specific SoundCloud user, ordered with the most recent likes first.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-likes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-likes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-likes", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-likes', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-likes", {
  "url": "https://soundcloud.com/flume"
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
	result, err := c.Run(ctx, "soundcloud/artist-likes", sandbase.Params{
		"url": "https://soundcloud.com/flume",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/artist-likes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns tracks and playlists liked by a designated SoundCloud user. Provide a profile URL, a numeric account ID, or a track URL associated with the artist. Results return up to 20 entries per page alongside pagination tokens for navigating full histories.

### Use cases

- Analyze an artist's musical influences by reviewing their recent likes.
- Curate discovery playlists based on items favorited by specific creators.
- Monitor user listening trends across different genres over time.
- Sync and back up an account's liked media collection to an external database.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-likes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://soundcloud.com/flume"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artist_likes",
  "count": 20,
  "next_page_token": "pt1.achDIjU_XMK2u6bHQFrfdEKrpdb5iKekqfAv-EWPl3A9CIENHbG50LkrVed3BztVp6zr_ef9kvTCpBb11veEFTRaLtD5ylwPzbU3fyQj_B2l-QHsy8H_oyfKQyuct4PpKYBpkaS6CVvwhh3ZekvE5gpvO...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_id": "40938737",
      "artist_name": "evian christ",
      "artwork_url": "https://i1.sndcdn.com/artworks-d6319b44-61a6-486f-9e9c-aba466cdadf0-0-large.jpg",
      "duration_sec": 2727,
      "duration_seconds": 2727,
      "id": "1663917667",
      "like_count": 440,
      "liked_at": "2026-11-16T08:14:57+00:00",
      "platform": "soundcloud",
      "title": "Revanchist",
      "type": "playlist",
      "url": "https://soundcloud.com/evianchrist/sets/revanchist-1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor string to pass in the page_token parameter for the next page of likes. |
| `results[].id` | Unique numeric identifier for the liked track or playlist. |
| `results[].type` | Classification of the liked item, such as track or playlist. |
| `results[].title` | Title of the liked track or playlist. |
| `results[].artist_name` | Display name of the artist who uploaded the item. |
| `results[].liked_at` | Timestamp showing when the target account liked the item. |
| `results[].duration_seconds` | Length of the audio track or playlist in seconds. |
| `results[].like_count` | Total count of likes the item has received across SoundCloud. |
| `results[].url` | Direct link to the track or playlist on SoundCloud. |

### Notes

- Accepts a full artist profile URL, a numeric user ID, or a track URL (which resolves to its uploader).
- Results return up to 20 items per response, ordered from newest like to oldest.
- For pagination, pass the next_page_token from the response into the page_token query parameter on the next call.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-likes.json`](../../../catalog/models/soundcloud/artist-likes.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-likes
