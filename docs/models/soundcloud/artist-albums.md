# SoundCloud Artist Albums API: pricing, parameters and code examples

`soundcloud/artist-albums` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-albums#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List public albums released by a specific SoundCloud artist using their profile URL, numeric user ID, or track link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-albums#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-albums#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-albums", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-albums', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-albums", {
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
	result, err := c.Run(ctx, "soundcloud/artist-albums", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/artist-albums` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves public albums from a chosen SoundCloud artist profile. It accepts an artist profile URL, numeric artist ID, or track link as input. Results include track counts, playback durations, genres, and engagement metrics.

### Use cases

- Catalog an artist's discography for music research and metadata archives.
- Track album engagement metrics such as likes and repost counts across an artist profile.
- Identify multi-track album releases to differentiate major projects from standalone singles.
- Audit genre classifications across all long-form releases by a musician.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-albums" \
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
  "action": "artist_albums",
  "count": 11,
  "next_page_token": "pt1.nM7z-6bLzRs7-x-AbKA_WXaGRa_gvWbn2T6wjMEE_S3A2dkpJEvjPmZkeFVsvfj09rhs7Asag3Pv6pG4N9AWjZEItW9hJYpDjIwzEmnXlCNFLILQTSMd6-LPlXMQCFkF2_-fRrv2PTxbdTjb3v73YOH1Y...",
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
      "artwork_url": "https://i1.sndcdn.com/artworks-545908a4-40e4-4c6b-845e-7acf27ded429-0-large.jpg",
      "duration_sec": 1931,
      "duration_seconds": 1931,
      "genre": "Electronic",
      "id": "2042574897",
      "is_album": true,
      "like_count": 1030,
      "platform": "soundcloud",
      "posted_at": "2025-08-22T00:00:00+00:00",
      "repost_count": 71,
      "title": "DUMB",
      "track_count": 10,
      "url": "https://soundcloud.com/flume/sets/dumb-499556491"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the album. |
| `results[].title` | Title of the album. |
| `results[].track_count` | Total number of tracks included in the album. |
| `results[].duration_seconds` | Total length of all tracks in the album combined, measured in seconds. |
| `results[].genre` | Musical genre assigned to the album. |
| `results[].like_count` | Total number of user likes on the album. |
| `results[].repost_count` | Total number of user reposts for the album. |
| `next_page_token` | Opaque string used as page_token in the next request to fetch the next page of albums. |

### Notes

- Accepts an artist profile link, a numeric artist ID, or a track URL that resolves to its uploader.
- Returns up to 20 albums per page.
- Pass next_page_token into page_token to fetch subsequent pages.
- An artist profile with no albums returns an empty results list.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-albums.json`](../../../catalog/models/soundcloud/artist-albums.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-albums
