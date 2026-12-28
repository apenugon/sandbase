# Rumble Video Details API: pricing, parameters and code examples

`rumble/video` · data API · Rumble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/rumble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rumble%2Fvideo#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up comprehensive metadata, engagement stats, and uploader details for a specific Rumble video using its web address.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fvideo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fvideo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/video", "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rumble/video', {'url': 'https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("rumble/video", {
  "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"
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
	result, err := c.Run(ctx, "rumble/video", sandbase.Params{
		"url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/rumble/video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment…  |

## Details

This endpoint returns metadata for a Rumble video, including view counts, vote scores, duration, tags, and uploader profile details. It requires a valid Rumble video URL to retrieve the video record.

### Use cases

- Track view counts and engagement metrics over time for performance benchmarking.
- Collect tags and categories to analyze trending topics on the platform.
- Extract embed URLs and thumbnail images for media display feeds.
- Verify uploader follower counts and channel verification status across content items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rumble/video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment search. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "video",
  "platform": "rumble",
  "results": {
    "author_followers": 78680,
    "author_name": "steveinman",
    "author_url": "https://rumble.com/user/steveinman",
    "author_verified": true,
    "category": "Viral",
    "comment_count": 8,
    "dislike_count": 0,
    "duration_sec": 204,
    "duration_seconds": 204,
    "embed_url": "https://rumble.com/embed/v7b7idu/",
    "id": "v7de1j2",
    "is_live": false,
    "is_monetized": true,
    "is_short": false,
    "like_count": 511,
    "platform": "rumble",
    "posted_at": "2026-07-28T17:10:47+00:00",
    "revenue": 0,
    "tags": [
      "Stupid Criminals"
    ],
    "thumbnail_url": "https://hugh.cdn.rumble.cloud/video/fww1/85/s8/6/-/G/A/K/-GAKA.OvCc.jpg",
    "title": "Coffee & Justice: FAFO Buffet",
    "url": "https://rumble.com/v7de1j2-coffee-and-justice-fafo-buffet.html",
    "view_count": 14292,
    "vote_score": 511
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier assigned to the video. |
| `results.title` | Title of the video. |
| `results.view_count` | Total recorded views on the video. |
| `results.like_count` | Total number of likes received by the video. |
| `results.comment_count` | Total number of comments on the video. |
| `results.duration_seconds` | Length of the video measured in seconds. |
| `results.author_name` | Username of the channel that uploaded the video. |
| `results.tags[]` | Descriptive keywords assigned to the video. |
| `results.embed_url` | URL used to display the video player inside external web pages. |

### Notes

- Input must be a valid Rumble video URL.
- Flags like is_live, is_monetized, and is_short indicate the video type and status.
- Duration is provided in both duration_sec and duration_seconds fields.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rumble/video.json`](../../../catalog/models/rumble/video.json) · Store page: https://www.sandbase.ai/model/rumble/video
