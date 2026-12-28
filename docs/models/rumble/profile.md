# Rumble Channel and Video Details API: pricing, parameters and code examples

`rumble/profile` · data API · Rumble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/rumble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rumble%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Fetch channel metadata, user profile metrics, or video details using a direct Rumble URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/profile", "url": "https://rumble.com/c/WWE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rumble/profile', {'url': 'https://rumble.com/c/WWE'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("rumble/profile", {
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
	result, err := c.Run(ctx, "rumble/profile", sandbase.Params{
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

Same call via the path form: `POST /v1/api/rumble/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies a Rumble channel URL for profile and user_posts, or a video URL for video and comments. For comments, it parses comments and replies from the video detail page rather than serving as a standalone comment…  |

## Details

This endpoint inspects Rumble URLs to return channel profile data or video information. Provide a valid Rumble channel URL to retrieve metrics such as follower counts, total views, and verification status, or a video URL to parse video content and comments.

### Use cases

- Audit audience metrics and follower counts for specific Rumble creators.
- Verify channel authenticity by checking badges and verification flags.
- Aggregate channel statistics including total video counts and view counts for competitive research.
- Extract channel branding assets such as avatar and banner image URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rumble/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://rumble.com/c/WWE"}'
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
  "action": "profile",
  "platform": "rumble",
  "results": {
    "avatar_url": "https://hugh.cdn.rumble.cloud/video/z8/A/b/x/E/AbxEa.baa-WWE-tq92g9.jpeg",
    "badge": "premium",
    "banner_url": "https://hugh.cdn.rumble.cloud/video/z8/A/b/x/E/AbxEa.caa.5-WWE-tq92ct.jpeg",
    "channel_id": "_c7958618",
    "follower_count": 60204,
    "is_verified": true,
    "joined_at": "2026-09-17T00:00:00+00:00",
    "name": "WWE",
    "platform": "rumble",
    "subscriber_count": 0,
    "twitter_url": "https://twitter.com/wwe",
    "url": "https://rumble.com/c/WWE",
    "username": "WWE",
    "video_count": 147,
    "view_count": 3379482
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of entity returned by the query, such as profile. |
| `results.channel_id` | The unique internal identifier for the channel. |
| `results.follower_count` | The total number of followers on the channel. |
| `results.is_verified` | Indicates whether the channel has a verified status. |
| `results.name` | The display name of the channel. |
| `results.username` | The handle or username associated with the channel. |
| `results.video_count` | The total count of videos hosted on the channel. |
| `results.view_count` | The cumulative count of views across all videos on the channel. |

### Notes

- Requires a valid Rumble channel URL (such as https://rumble.com/c/WWE) or video URL in the url parameter.
- Passing a video URL parses video information and nested comments from the video page instead of profile data.
- Fields such as subscriber_count may return 0 depending on whether the channel exposes follower or subscriber figures.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rumble/profile.json`](../../../catalog/models/rumble/profile.json) · Store page: https://www.sandbase.ai/model/rumble/profile
