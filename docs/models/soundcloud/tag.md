# SoundCloud New Tracks by Tag API: pricing, parameters and code examples

`soundcloud/tag` · data API · SoundCloud · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/soundcloud.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=soundcloud%2Ftag#inspect)

**Price:** $0.00575 per run in this example (actual price may vary) · **Modes:** sync

List the newest public tracks on SoundCloud associated with a specific tag. Filter by tag name to retrieve track metadata, audio duration, engagement statistics, and artist profiles.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.00575 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.00575)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ftag#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=soundcloud%2Ftag#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "soundcloud/tag", "tag": "lofi"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('soundcloud/tag', {'tag': 'lofi'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("soundcloud/tag", {
  "tag": "lofi"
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
	result, err := c.Run(ctx, "soundcloud/tag", sandbase.Params{
		"tag": "lofi",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/soundcloud/tag` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | One tag, such as lofi or house, with or without the leading #, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns recently uploaded public audio tracks matching a designated tag. It requires a tag string, such as a genre or mood label, with optional pagination tokens for continuing through results. Each entry contains track details, audio metrics, artist information, and direct URLs.

### Use cases

- Track fresh audio uploads across specific genres such as lofi or house.
- Discover emerging artists who recently uploaded tracks under niche music tags.
- Monitor tag-specific activity and initial play counts for newly posted content.
- Aggregate recently posted songs for music curation feeds and playlist tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/soundcloud/tag" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "lofi"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | One tag, such as lofi or house, with or without the leading #, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag",
  "count": 19,
  "next_page_token": "pt1.ogQa5b0QBmIh9Mc7-5kssxBHMKG0D0QzPBhmQrf1YmUAM-5ROW7pCHPeJyy7dEvBeTP6PUYSAk8iBb848zcaBU4SfLZtRH1JS0eljzEwYR-__G1L8vWna-fI5i5pwnVClXsOjpKI5haiU_-bfVS4es-zz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "soundcloud",
  "results": [
    {
      "artist_avatar_url": "https://i1.sndcdn.com/avatars-GpYj5XuIXtu4zcHc-DYkY5A-large.jpg",
      "artist_follower_count": 68,
      "artist_id": "422351384",
      "artist_name": "Jak Rakiro",
      "artist_url": "https://soundcloud.com/rakiro-disregard-for-gravity",
      "artist_verified": false,
      "artwork_url": "https://i1.sndcdn.com/artworks-bJE3QzIv6tP2sBLk-P2pZBg-large.jpg",
      "comment_count": 0,
      "download_count": 0,
      "duration_sec": 353,
      "duration_seconds": 353,
      "genre": "Ambient",
      "id": "2464972260",
      "license": "all-rights-reserved",
      "like_count": 0,
      "platform": "soundcloud",
      "play_count": 2,
      "posted_at": "2026-12-27T17:49:49+00:00",
      "repost_count": 0,
      "tags": [
        "LoFi"
      ],
      "text": "[Intro — Gentle Rhodes Piano]\n[Soft Vinyl Crackle]\n[Deep Rolling Sub-Bass]\n[Female Soft Humming]\n\n[Verse 1 — Male Solo, Deep Resonant Bass]\nI watch the lands...",
      "title": "The Chaos Down Below",
      "url": "https://soundcloud.com/rakiro-disregard-for-gravity/the-chaos-down-below",
      "waveform_url": "https://wave.sndcdn.com/hV2fXGpsIKWp_m.json"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token passed back as page_token in a subsequent request to access the next page of results. |
| `results[].id` | Unique numeric identifier for the track. |
| `results[].title` | Title of the track. |
| `results[].posted_at` | Date and time when the track was uploaded, in ISO 8601 format. |
| `results[].play_count` | Total count of stream plays recorded for the track. |
| `results[].duration_seconds` | Total length of the track in seconds. |
| `results[].artist_name` | Display name of the artist who uploaded the track. |
| `results[].artist_id` | Unique numeric identifier for the artist profile. |
| `results[].tags[]` | List of tag strings associated with the track. |

### Notes

- The tag parameter accepts up to 100 characters and works with or without a leading hash symbol.
- Pagination requires passing the exact next_page_token string into page_token while keeping the tag parameter unchanged.
- The final page of results omits the next_page_token value.
- Freshly uploaded tracks often show a play_count, like_count, and repost_count of zero.

### Pricing

$0.00575 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/soundcloud/tag.json`](../../../catalog/models/soundcloud/tag.json) · Store page: https://www.sandbase.ai/model/soundcloud/tag
