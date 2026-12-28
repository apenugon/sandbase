# Dailymotion Video Details API: pricing, parameters and code examples

`dailymotion/video` · data API · Dailymotion · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dailymotion.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dailymotion%2Fvideo#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, engagement metrics, and channel information for a Dailymotion video using its page URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fvideo#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dailymotion%2Fvideo#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dailymotion/video", "url": "https://www.dailymotion.com/video/x8da13x"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dailymotion/video', {'url': 'https://www.dailymotion.com/video/x8da13x'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dailymotion/video", {
  "url": "https://www.dailymotion.com/video/x8da13x"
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
	result, err := c.Run(ctx, "dailymotion/video", sandbase.Params{
		"url": "https://www.dailymotion.com/video/x8da13x",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dailymotion/video` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the full Dailymotion web link corresponding to the requested action scope: a video page URL for video or comments, a channel page URL for channel or channel_videos, or a playlist page URL for playlist.…  |

## Details

This endpoint returns detailed metadata for a specific Dailymotion video given its web link. Output data includes titles, descriptions, categories, tags, runtimes, channel attribution, and engagement metrics such as views and likes. The request requires a full Dailymotion video URL.

### Use cases

- Track view and like counts on specific news and entertainment videos over time.
- Collect video descriptions, tags, and category labels for content categorization workflows.
- Extract channel identifiers and channel URLs to map video creators across platforms.
- Retrieve video thumbnails and duration metrics for indexing video catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dailymotion/video" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.dailymotion.com/video/x8da13x"}'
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
  "action": "video",
  "platform": "dailymotion",
  "results": {
    "category": "NEWS",
    "channel_id": "xm13vs",
    "channel_name": "euronews (in English)",
    "channel_url": "https://www.dailymotion.com/euronews-en",
    "comment_count": 0,
    "created_at": "2022-08-26T16:58:28+00:00",
    "description": "The Artemis 1 mission is a crucial unmanned test flight, which comes ahead of the crewed missions Artemis 2 and 3.",
    "duration_sec": 44,
    "duration_seconds": 44,
    "id": "x8da13x",
    "is_live": false,
    "like_count": 70,
    "platform": "dailymotion",
    "tags": [
      "NASA"
    ],
    "thumbnail_url": "https://s2.dmcdn.net/v/UAN4T1g3RdopsDgwB/x720",
    "title": "Artemis 1: Everything you need to know about NASA’s first Moon mission launch in 50 years",
    "url": "https://www.dailymotion.com/video/x8da13x",
    "view_count": 1615806
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier of the Dailymotion video. |
| `results.title` | Title assigned to the video. |
| `results.description` | Text description provided for the video content. |
| `results.channel_name` | Display name of the channel hosting the video. |
| `results.duration_seconds` | Total duration of the video expressed in seconds. |
| `results.view_count` | Total number of views the video has accumulated. |
| `results.like_count` | Total number of likes recorded for the video. |
| `results.tags[]` | Topic keyword associated with the video. |
| `results.thumbnail_url` | Direct link to the video preview image. |
| `results.created_at` | Timestamp indicating when the video was uploaded. |

### Notes

- The input url must be a full Dailymotion video web link.
- The comment_count field is only returned on a subset of requests.
- This endpoint retrieves video metadata only and does not return media streams or subtitle tracks.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dailymotion/video.json`](../../../catalog/models/dailymotion/video.json) · Store page: https://www.sandbase.ai/model/dailymotion/video
