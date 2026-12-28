# Douyin Batch Video Play Counts API: pricing, parameters and code examples

`douyin/web/multi-video-play-count` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fweb%2Fmulti-video-play-count#inspect)

**Price:** $0.02 per call · **Modes:** sync

Get public play counts and engagement metrics for multiple Douyin videos using a list of video IDs.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fweb%2Fmulti-video-play-count#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fweb%2Fmulti-video-play-count#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/web/multi-video-play-count", "aweme_ids": "7512756548356492544,7695699449444816817"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/web/multi-video-play-count', {'aweme_ids': '7512756548356492544,7695699449444816817'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/web/multi-video-play-count", {
  "aweme_ids": "7512756548356492544,7695699449444816817"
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
	result, err := c.Run(ctx, "douyin/web/multi-video-play-count", sandbase.Params{
		"aweme_ids": "7512756548356492544,7695699449444816817",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/web/multi-video-play-count` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `aweme_ids` | string | yes | Comma-separated video ids, up to 20  |

## Details

This endpoint returns play counts, like counts, and release timestamps for up to 20 Douyin videos per query. It accepts a comma-separated string of video identifiers. Each entry in the response indicates data availability and execution status.

### Use cases

- Track viewing velocity across multiple video campaigns at regular intervals.
- Compare view-to-like engagement ratios across competitor clips.
- Monitor performance metrics for newly posted clips on a creator profile.
- Audit active video IDs to identify private, missing, or unavailable posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/web/multi-video-play-count" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"aweme_ids": "7512756548356492544,7695699449444816817"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `aweme_ids` | string | Yes | Comma-separated video ids, up to 20 |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "failed_count": 0,
  "success_count": 2,
  "total": 2,
  "videos": [
    {
      "aweme_id": "7512756548356492544",
      "digg_count": 190201,
      "is_available": true,
      "play_count": 2268312,
      "publish_time": 1749199950,
      "success": true
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | Total number of unique video IDs evaluated in the request. |
| `success_count` | Number of video queries that completed successfully. |
| `failed_count` | Number of video queries that failed. |
| `videos[].aweme_id` | Unique identifier of the Douyin video. |
| `videos[].success` | Status flag indicating whether the lookup succeeded for this specific video. |
| `videos[].is_available` | Indicates whether play counts can be viewed for this post. |
| `videos[].play_count` | Total public play count for the video. |
| `videos[].digg_count` | Total number of likes on the video. |
| `videos[].publish_time` | Unix timestamp in seconds indicating when the video was released. |

### Notes

- Accepts up to 20 comma-separated video IDs in the aweme_ids parameter.
- Duplicate video IDs in the input string are filtered out automatically.
- The is_available field returns false and play_count returns 0 for image posts, live photos, private videos, and missing content.
- A failure on an individual video ID does not interrupt the retrieval of the remaining videos in the batch.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/web/multi-video-play-count.json`](../../../../catalog/models/douyin/web/multi-video-play-count.json) · Store page: https://www.sandbase.ai/model/douyin/web/multi-video-play-count
