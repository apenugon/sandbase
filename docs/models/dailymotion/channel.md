# Dailymotion Channel Details API: pricing, parameters and code examples

`dailymotion/channel` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fchannel#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get profile information, audience metrics, and recent video uploads for any Dailymotion channel using its page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fchannel#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fchannel#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/channel", "url": "https://www.dailymotion.com/euronews-en"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/channel', {'url': 'https://www.dailymotion.com/euronews-en'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/channel", {
  "url": "https://www.dailymotion.com/euronews-en"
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
	result, err := c.Run(ctx, "dailymotion/channel", sandbase.Params{
		"url": "https://www.dailymotion.com/euronews-en",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/channel` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist.…  |

## Details

This endpoint retrieves metadata for a specified Dailymotion channel, including its handle, follower count, total video count, and avatar image. It also returns a list of recent video uploads complete with titles, duration, and engagement statistics. Input requires a valid Dailymotion channel URL.

### Use cases

- Track follower growth and upload volume for specific content creators over time.
- Monitor recent video uploads and view counts from news channels.
- Extract channel profile details and avatar links to display in a creator dashboard.
- Audit video metadata including tags, categories, and durations for competitive research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/channel" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/euronews-en"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist. Fetches video metadata or text comments without downloading video media or subtitle tracks. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel",
  "platform": "dailymotion",
  "results": {
    "avatar_url": "https://s1.dmcdn.net/u/2D9_e1gUk8QiZyLTW/240x240",
    "channel_id": "xm13vs",
    "description": "euronews on Dailymotion brings you a daily dose of international news curated and explained.<br /><br />Beyond headlines and sensationalism, euronews offers ...",
    "display_name": "euronews (in English)",
    "follower_count": 16955,
    "name": "euronews (in English)",
    "platform": "dailymotion",
    "recent_videos": [
      {
        "category": "NEWS",
        "channel_id": "xm13vs",
        "channel_name": "euronews (in English)",
        "channel_url": "https://www.dailymotion.com/euronews-en",
        "comment_count": 0,
        "created_at": "2026-12-27T07:18:29+00:00",
        "description": "Lasting memories: Meet the French film fans giving old home movies a new lease of life <br /><br />A group of travelling archivists in France is rescuing for...",
        "duration_seconds": 182,
        "id": "xc03d9a",
        "is_live": false,
        "like_count": 0,
        "tags": [
          "Culture News"
        ],
        "thumbnail_url": "https://s1.dmcdn.net/v/hGXNU1hCBlJaaCJPq/x720",
        "title": "Lasting memories: Meet the French film fans giving old home movies a new lease of life",
        "url": "https://www.dailymotion.com/video/xc03d9a",
        "view_count": 138
      }
    ],
    "url": "https://www.dailymotion.com/euronews-en",
    "username": "euronews-en",
    "video_count": 104018
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.channel_id` | Unique alphanumeric identifier of the Dailymotion channel. |
| `results.display_name` | Public display name of the channel. |
| `results.follower_count` | Total number of users following the channel. |
| `results.video_count` | Total number of videos uploaded to the channel. |
| `results.recent_videos[].id` | Unique identifier of a recently uploaded video. |
| `results.recent_videos[].title` | Title of the video. |
| `results.recent_videos[].duration_seconds` | Length of the video in seconds. |
| `results.recent_videos[].view_count` | Total number of views recorded for the video. |
| `results.recent_videos[].tags[]` | Tag or topic label assigned to the video. |

### Notes

- The input url parameter must be a full Dailymotion channel link, such as https://www.dailymotion.com/euronews-en.
- The recent_videos array contains a limited selection of the most recent uploads from the channel.
- Descriptions in channel and video results may contain HTML formatting tags like <br />.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/channel.json`](../../../catalog/models/dailymotion/channel.json) · Store page: https://www.sandbase.ai/model/dailymotion/channel
