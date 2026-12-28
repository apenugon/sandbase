# Dailymotion Channel Videos API: pricing, parameters and code examples

`dailymotion/channel-videos` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fchannel-videos#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List video uploads and metadata from a specified Dailymotion channel URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fchannel-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fchannel-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/channel-videos", "url": "https://www.dailymotion.com/euronews-en"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/channel-videos', {'url': 'https://www.dailymotion.com/euronews-en'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/channel-videos", {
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
	result, err := c.Run(ctx, "dailymotion/channel-videos", sandbase.Params{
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

Same call via the path form: `POST /v1/api/dailymotion/channel-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist.…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns uploaded videos from a Dailymotion channel. Each item includes metadata such as titles, view counts, durations, upload timestamps, and thumbnail links. The request requires a full Dailymotion channel URL and supports optional pagination parameters.

### Use cases

- Track new video uploads and publishing cadence from specific news or entertainment channels.
- Analyze view counts and duration metrics across an entire channel catalog.
- Collect video tags and category classifications to monitor content trends.
- Retrieve video links and thumbnail URLs to populate external video discovery feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/channel-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/euronews-en"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist. Fetches video metadata or text comments without downloading video media or subtitle tracks. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "channel_videos",
  "count": 20,
  "next_page_token": "pt1.97fB0nk5JWSmGxfRQhbAv9QsAQSgTC7kuqvjEUZzvlznKToNy7rnT_QCGtySsyNsA9e3CAjKf0iWqYupMQvBT1J0ptejbWBe-IajnOOuYTk_RbWkZ1dnggnlftN1IaH_gvJvVqKbESMg0UwsUDBh3Mac3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dailymotion",
  "results": [
    {
      "category": "NEWS",
      "channel_id": "xm13vs",
      "channel_name": "euronews (in English)",
      "channel_url": "https://www.dailymotion.com/euronews-en",
      "comment_count": 0,
      "created_at": "2026-12-27T07:18:29+00:00",
      "description": "Lasting memories: Meet the French film fans giving old home movies a new lease of life <br /><br />A group of travelling archivists in France is rescuing for...",
      "duration_sec": 182,
      "duration_seconds": 182,
      "id": "xc03d9a",
      "is_live": false,
      "like_count": 0,
      "platform": "dailymotion",
      "tags": [
        "Culture News"
      ],
      "thumbnail_url": "https://s1.dmcdn.net/v/hGXNU1hCBlJaaCJPq/x720",
      "title": "Lasting memories: Meet the French film fans giving old home movies a new lease of life",
      "url": "https://www.dailymotion.com/video/xc03d9a",
      "view_count": 138
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the video. |
| `results[].title` | The headline or title of the video. |
| `results[].duration_seconds` | The runtime of the video measured in seconds. |
| `results[].view_count` | The total number of views the video has received. |
| `results[].created_at` | The timestamp indicating when the video was uploaded, formatted in ISO 8601. |
| `results[].tags[]` | Topic keywords and format indicators assigned to the video. |
| `results[].thumbnail_url` | The direct web address for the preview thumbnail image. |
| `next_page_token` | The pagination token required to retrieve the subsequent batch of videos. |

### Notes

- The url parameter must contain a complete Dailymotion channel URL.
- The limit parameter accepts an integer between 1 and 100, defaulting to 20.
- To access subsequent pages, provide the next_page_token value in the page_token parameter within 24 hours.
- Properties such as description, comment_count, and is_live are only populated on a subset of video items.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/channel-videos.json`](../../../catalog/models/dailymotion/channel-videos.json) · Store page: https://www.sandbase.ai/model/dailymotion/channel-videos
