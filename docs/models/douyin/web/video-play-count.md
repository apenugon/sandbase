# Douyin Video Play and Like Metrics API: pricing, parameters and code examples

`douyin/web/video-play-count` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fweb%2Fvideo-play-count#inspect)

**Price:** $0.001 per call · **Modes:** sync

Look up public view counts, like counts, and release timestamps for a specific Douyin video using its video ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fweb%2Fvideo-play-count#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fweb%2Fvideo-play-count#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/web/video-play-count", "aweme_id": "7512756548356492544"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/web/video-play-count', {'aweme_id': '7512756548356492544'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/web/video-play-count", {
  "aweme_id": "7512756548356492544"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "douyin/web/video-play-count", sandbase.Params{
		"aweme_id": "7512756548356492544",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/web/video-play-count` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `aweme_id` | string | yes | Video id  |

## Details

This endpoint returns public engagement statistics for a designated Douyin video, including play count, like count, and posting time. Requests require a single video identifier (aweme_id). If the video is private, missing, or an image post, availability flags and metric totals reflect this status.

### Use cases

- Track view count growth and performance velocity for specific Douyin video clips.
- Verify like-to-view engagement ratios across competitive video content.
- Monitor video availability to detect when content becomes inaccessible or private.
- Collect historical reach data based on the original release timestamp.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/web/video-play-count" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"aweme_id": "7512756548356492544"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `aweme_id` | string | Yes | Video id |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aweme_id": "7512756548356492544",
  "digg_count": 190201,
  "is_available": true,
  "play_count": 2268312,
  "publish_time": 1749199950
}
```

### Response fields

| Field | Meaning |
|---|---|
| `aweme_id` | The unique string identifier of the Douyin video. |
| `digg_count` | The total number of likes received by the video. |
| `is_available` | Boolean indicator showing if video metrics are accessible. |
| `play_count` | The total number of times the video has been viewed. |
| `publish_time` | The Unix timestamp in seconds indicating when the video was uploaded. |

### Notes

- The aweme_id parameter must be supplied as a string representation of the video ID.
- When is_available is false, play_count, digg_count, and publish_time default to 0.
- Play metrics are unavailable for image posts, live-photo content, private videos, and deleted entries.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/web/video-play-count.json`](../../../../catalog/models/douyin/web/video-play-count.json) · Store page: https://www.sandbase.ai/model/douyin/web/video-play-count
