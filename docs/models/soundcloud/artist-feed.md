# SoundCloud Artist Profile Feed API: pricing, parameters and code examples

`soundcloud/artist-feed` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Fartist-feed#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List chronological profile activity, including uploads and reposts, for a specified SoundCloud artist. Accepts an artist profile link, a track link, or a numeric artist ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-feed#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Fartist-feed#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/artist-feed", "url": "https://soundcloud.com/flume"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/artist-feed', {'url': 'https://soundcloud.com/flume'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/artist-feed", {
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
	result, err := c.Run(ctx, "soundcloud/artist-feed", sandbase.Params{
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

Same call via the path form: `POST /v1/api/soundcloud/artist-feed` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An artist's profile link such as https://soundcloud.com/edsheeran, or just the numeric ID (artist_id on result rows, or id on search_users rows). A track link is read as its uploader.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves an artist's complete profile feed in chronological order, displaying uploads and reposts together. It requires an artist profile URL, track URL, or numeric user ID. Subsequent pages are retrieved by passing the returned page token.

### Use cases

- Monitor an artist's recent track releases and reposts over time.
- Track engagement metrics like play counts and likes across a creator's catalog.
- Aggregate profile activity into external music discovery tools or dashboards.
- Analyze an artist's reposting patterns and music sharing habits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/artist-feed" \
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
  "action": "artist_feed",
  "count": 17,
  "next_page_token": "pt1.qnJLouCuH7DV-ZFZeXxYP8z7DOGgObXHCpGvktSDRgPQDn4RNCkvVnt_E9GuICQC6-9SSufNR-o6cZDYoKsW_ykPsnB_km271X0MoDq13__LvWN953K75OhocSo8S2oHFAf2PlUsfCaHu90fMS4Yrx6cJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artwork_url": "https://i1.sndcdn.com/artworks-bvBQ1BhZQSM2-0-large.jpg",
      "display_name": "Flume",
      "duration_sec": 126,
      "duration_seconds": 126,
      "event_type": "track",
      "genre": "Electronic",
      "id": "00000198-cf13-3800-ffff-ffff931c15e6",
      "like_count": 1180,
      "platform": "soundcloud",
      "play_count": 39028,
      "posted_at": "2025-08-22T00:00:00+00:00",
      "target_id": "2119863225",
      "target_type": "track",
      "title": "All Of The Worlds",
      "url": "https://soundcloud.com/flume/all-of-the-worlds",
      "user_id": "2976616"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Title of the track or item in the feed. |
| `results[].event_type` | Category of feed event identifying whether the entry is an upload or a repost. |
| `results[].play_count` | Total number of plays recorded for the track. |
| `results[].like_count` | Total number of user likes received for the item. |
| `results[].posted_at` | Timestamp indicating when the item appeared on the profile feed. |
| `results[].duration_sec` | Playback length of the track measured in seconds. |
| `results[].url` | Direct link to the track on SoundCloud. |
| `next_page_token` | Cursor token used to fetch the subsequent page of feed results. |

### Notes

- Accepts a full artist profile URL, a track link, or a raw numeric user ID.
- Each page yields up to 20 chronological feed events.
- To paginate, provide next_page_token as the page_token in the next call without modifying other parameters.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/artist-feed.json`](../../../catalog/models/soundcloud/artist-feed.json) · Store page: https://www.sandbase.ai/model/soundcloud/artist-feed
