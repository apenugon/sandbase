# Rumble Channel Posts API: pricing, parameters and code examples

`rumble/user-posts` · data API · Rumble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/rumble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rumble%2Fuser-posts#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List video posts and engagement metrics from a specified Rumble channel URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=50 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/user-posts", "url": "https://rumble.com/c/WWE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rumble/user-posts', {'url': 'https://rumble.com/c/WWE'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("rumble/user-posts", {
  "url": "https://rumble.com/c/WWE"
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
	result, err := c.Run(ctx, "rumble/user-posts", sandbase.Params{
		"url": "https://rumble.com/c/WWE",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/rumble/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. default `10`; range 1–50 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns video posts and shorts associated with a target Rumble channel. Each record includes metadata such as titles, view counts, durations, and timestamps. Provide a channel URL to retrieve the most recent uploads.

### Use cases

- Track video view counts and engagement metrics for a specific Rumble creator.
- Collect video tags and durations from recent uploads across competitor channels.
- Separate standard landscape videos from short-form content using format flags.
- Archive a channel's catalog of video links and thumbnail image locations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rumble/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://rumble.com/c/WWE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment search. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 10,
  "next_page_token": "pt1.OgENsR7kGZm1RGLFZlG5eSPjBP8AhiOLxnUIOWwuFlkF3G__ok7fv0jJBIdTZ-aGXrXhOIPgcN-144tXp2IE9rNqlbFT6EP5PwkT_FTsqSSFJjl-Ranw8HlgHd6CAujTj2zDZt7tWQlXtG1jxTAQE4wlN...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "rumble",
  "results": [
    {
      "author_followers": 60205,
      "author_name": "WWE",
      "author_url": "https://rumble.com/c/WWE",
      "author_verified": true,
      "comment_count": 1,
      "dislike_count": 0,
      "duration_sec": 14,
      "duration_seconds": 14,
      "id": "v7k4wby",
      "is_live": false,
      "is_monetized": true,
      "is_short": true,
      "like_count": 15,
      "platform": "rumble",
      "posted_at": "2026-12-26T14:00:00+00:00",
      "revenue": 0,
      "tags": [
        "Professional Wrestling"
      ],
      "thumbnail_url": "https://hugh.cdn.rumble.cloud/video/fwe2/62/s8/6/U/Y/O/p/UYOpB.O-xb.jpg",
      "title": "Not the Minihausen! 😭",
      "url": "https://rumble.com/shorts/v7k4wby",
      "view_count": 1195,
      "vote_score": 15
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique alphanumeric identifier for the video post. |
| `results[].title` | Title of the video or short. |
| `results[].url` | Direct link to view the video post on Rumble. |
| `results[].posted_at` | Date and time when the video was uploaded in ISO 8601 format. |
| `results[].duration_seconds` | Total duration of the video in seconds. |
| `results[].view_count` | Total number of views the video has accumulated. |
| `results[].like_count` | Number of positive votes received by the video. |
| `results[].is_short` | Boolean indicating whether the video is classified as a short. |
| `next_page_token` | Opaque token passed to fetch the next page of channel posts. |

### Notes

- Pass a full Rumble channel link such as https://rumble.com/c/WWE into the url parameter.
- To paginate, provide the next_page_token string into page_token on subsequent calls.
- The limit parameter accepts integer values from 1 to 50 and defaults to 10.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rumble/user-posts.json`](../../../catalog/models/rumble/user-posts.json) · Store page: https://www.sandbase.ai/model/rumble/user-posts
