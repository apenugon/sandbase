# SoundCloud Artist Playlists API: pricing, parameters and code examples

`soundcloud/artist-playlists` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-playlists#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List public playlists curated by a specific SoundCloud artist using their profile link or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-playlists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-playlists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-playlists", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-playlists', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-playlists", {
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
	result, err := c.Run(ctx, "soundcloud/artist-playlists", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/artist-playlists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

Retrieve public playlists curated by a SoundCloud artist along with track counts, durations, and engagement metrics. Input an artist profile URL, numeric user ID, or track link to view their playlist collections. Use pagination tokens to browse through full discographies across multiple pages.

### Use cases

- Catalog all curated playlist compilations associated with a target artist profile.
- Monitor playlist popularity and audience reach using like counts and repost metrics.
- Extract track counts and total durations for an artist's playlist collections.
- Display an artist's custom playlist sets inside an external music listening dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-playlists" \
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
  "action": "artist_playlists",
  "count": 8,
  "next_page_token": "pt1.PZnZtSe-yj5bhX7ayklJ0rPeHF6xJRiXjiBYLxpD6mkCwjlM4LZnQcs0ZiqXMKFtxo15niSXHqW4J2WWaEzMIlKs1vVcPfhqQPPk-MHUfXObTjJwSQF9Tgfw-TrPm61L1CGbhHPeSCPEd9DWOLmHwh-wh...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_id": "2976616",
      "artist_name": "Flume",
      "artist_url": "https://soundcloud.com/flume",
      "artist_verified": true,
      "artwork_url": "https://i1.sndcdn.com/avatars-sAZPcKyZpXJ0J0u5-JHfNSg-large.jpg",
      "duration_sec": 615,
      "duration_seconds": 615,
      "id": "2059315872",
      "is_album": false,
      "like_count": 117,
      "platform": "soundcloud",
      "posted_at": "2025-07-31T17:19:38+00:00",
      "repost_count": 7,
      "title": "Emma Louise & Flume - DUMB",
      "track_count": 3,
      "url": "https://soundcloud.com/flume/sets/emma-louise-flume-dumb"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of playlist items returned in the current response page. |
| `next_page_token` | Pagination token required to fetch the next set of playlists. |
| `results[].id` | Unique numeric identifier for the playlist. |
| `results[].title` | Title of the playlist. |
| `results[].url` | Direct web link to the playlist on SoundCloud. |
| `results[].track_count` | Total number of audio tracks contained in the playlist. |
| `results[].duration_seconds` | Total playback time of the playlist in seconds. |
| `results[].like_count` | Total number of likes the playlist has accumulated. |
| `results[].repost_count` | Total number of times the playlist has been shared by users. |

### Notes

- The url parameter accepts an artist profile link, a numeric artist ID, or a track link, which evaluates to its uploader.
- Responses return up to 20 playlists per page.
- For pagination, provide the next_page_token value into the page_token field of the following request with other parameters unchanged.
- The last page of results contains no next_page_token.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-playlists.json`](../../../catalog/models/soundcloud/artist-playlists.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-playlists
