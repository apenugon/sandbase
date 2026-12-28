# TikTok Video Metrics API: pricing, parameters and code examples

`tiktok/analytics/video-metrics` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fanalytics%2Fvideo-metrics#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Retrieve detailed analytics for TikTok videos, including total views, likes, comments, favorites, and 14-day daily performance trends using a video identifier.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fanalytics%2Fvideo-metrics) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fanalytics%2Fvideo-metrics)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fanalytics%2Fvideo-metrics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fanalytics%2Fvideo-metrics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/analytics/video-metrics", "item_id": "7350810998023949599"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/analytics/video-metrics', {'item_id': '7350810998023949599'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/analytics/video-metrics", {
  "item_id": "7350810998023949599"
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
	result, err := c.Run(ctx, "tiktok/analytics/video-metrics", sandbase.Params{
		"item_id": "7350810998023949599",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/analytics/video-metrics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string | yes | Video ID, required parameter, can be obtained from video sharing links or TikTok Studio  |

## Details

Engagement metrics for a TikTok video by ID: likes, comments, favorites and other counters with their data status, plus a short generated summary of how the video performs.

### Use cases

- Compare a video's engagement with its peers.
- Report on campaign videos without manual checks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/analytics/video-metrics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "7350810998023949599"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | Video ID, required parameter, can be obtained from video sharing links or TikTok Studio |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "item_id": "7350810998023949599",
  "likes": {
    "value": 2005719
  },
  "comments": {
    "value": 8098
  },
  "favorites": {
    "value": 211784
  },
  "video_summary": {
    "content": "This post received more likes per view than most other posts. Consider incorporating similar element…"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `likes / comments / favorites` | Current totals in `value`. |
| `*_14_days` | Change over the last 14 days when available (`status` 2 means not available). |
| `video_summary.content` | Short generated description of the video's performance. |

### Notes

- `item_id` is the video's aweme_id; get it from a link with [TikTok Aweme ID](/apis/tiktok/web/aweme-id).

### Pricing

$0.001 per successful call. Failed calls, including lookups whose target does not exist, are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [TikTok Video Comment Keywords](/apis/tiktok/analytics/comment-keywords): Returns extracted keywords and topics from user comments on a TikTok video.
- [TikTok Creator Info and Milestones](/apis/tiktok/analytics/creator-info-and-milestones): Returns creator details and milestone history for a specified TikTok account.
- [Detect fake views in video](/apis/tiktok/analytics/detect-fake-views): Check whether a TikTok video has fake views.

---
Machine-readable: [`catalog/models/tiktok/analytics/video-metrics.json`](../../../../catalog/models/tiktok/analytics/video-metrics.json) · Store page: https://www.sandbase.ai/model/tiktok/analytics/video-metrics
