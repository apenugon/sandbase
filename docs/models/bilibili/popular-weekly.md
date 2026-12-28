# Bilibili Weekly Must-Watch Videos API: pricing, parameters and code examples

`bilibili/popular-weekly` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fpopular-weekly#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve the curated list of weekly must-watch videos from Bilibili by issue number, or access the latest issue by default.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fpopular-weekly#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fpopular-weekly#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/popular-weekly"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/popular-weekly', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/popular-weekly", {});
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
	result, err := c.Run(ctx, "bilibili/popular-weekly", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/popular-weekly` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `issue` | integer |  | Issue number, a positive integer such as 404; the latest issue when left out. An issue that does not exist returns an empty result.  |

## Details

This endpoint returns featured weekly videos from Bilibili alongside engagement metrics, creator profiles, and issue metadata. Users can supply an optional issue number to inspect historical editions or leave it blank to fetch the most recent issue. Each response includes video titles, play statistics, duration, and recommendation notes.

### Use cases

- Track top-performing video themes and formats across consecutive weekly editorial collections.
- Monitor engagement metrics such as view counts, coins, and favorites for featured platform videos.
- Discover high-performing creators selected for weekly platform highlights.
- Archive historical weekly selections and recommendation notes for content research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/popular-weekly" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `issue` | integer | No | Issue number, a positive integer such as 404; the latest issue when left out. An issue that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "popular_weekly",
  "count": 50,
  "platform": "bilibili",
  "results": [
    {
      "aid": "117800198801024",
      "author_avatar_url": "https://i2.hdslb.com/bfs/face/c0319584a242ef89b998d6471683195fa626cbd9.jpg",
      "author_id": "438213104",
      "author_name": "Flicker2045",
      "author_url": "https://space.bilibili.com/438213104",
      "category": "同人动画",
      "category_id": "2037",
      "cid": "44522145364",
      "coin_count": 96887,
      "comment_count": 9068,
      "danmaku_count": 11900,
      "duration_sec": 295,
      "duration_seconds": 295,
      "duration_text": "4:55",
      "favorite_count": 166045,
      "id": "BV1XAmRz1EQy",
      "ip_location": "云南",
      "is_original": false,
      "issue_ended_at": "2026-12-24T15:59:59+00:00",
      "issue_label": "第405期(1225更新)",
      "issue_name": "2026第405期 12.18 - 12.24",
      "issue_number": 405,
      "issue_started_at": "2026-12-17T16:00:00+00:00",
      "issue_subject": "万妖城怪谈",
      "issue_video_count": 50,
      "latest_issue_number": 405,
      "like_count": 580782,
      "part_count": 1,
      "platform": "bilibili",
      "posted_at": "2026-12-17T06:22:34+00:00",
      "recommend_reason": "好一个反客为主",
      "share_count": 34042,
      "text": "《万妖城怪谈》第三话|《我家闹人了》\n本作品使用@LibTV制作\n六岁那年，张大宝说自己床底下有鬼，全家都不信。二十六年后，那只鬼跑去报了案。“我家闹人了!”",
      "thumbnail_url": "https://i1.hdslb.com/bfs/archive/9f06e4c920006acc33ecef2297235c25939e0bcb.jpg",
      "title": "《我家闹人了》",
      "url": "https://www.bilibili.com/video/BV1XAmRz1EQy",
      "view_count": 7784640
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of videos included in the returned issue. |
| `results[].id` | The unique alphanumeric identifier for the video. |
| `results[].title` | The title of the video. |
| `results[].author_name` | The display name of the video creator. |
| `results[].view_count` | The total number of views the video has received. |
| `results[].like_count` | The total number of likes received by the video. |
| `results[].coin_count` | The number of coins awarded to the video by viewers. |
| `results[].recommend_reason` | The editorial comment explaining why the video was selected. |
| `results[].issue_number` | The sequential number of the weekly issue. |

### Notes

- Setting the issue parameter to a positive integer selects that specific week, while omitting it returns the latest issue.
- Requesting an issue number that does not exist returns an empty list in the results array.
- A standard weekly issue contains 50 recommended videos.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/popular-weekly.json`](../../../catalog/models/bilibili/popular-weekly.json) · Store page: https://www.sandbase.ai/model/bilibili/popular-weekly
