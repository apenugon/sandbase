# Rumble Trending Videos API: pricing, parameters and code examples

`rumble/trending` · data API · Rumble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/rumble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=rumble%2Ftrending#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List trending videos on Rumble filtered by time period and sorted by engagement metrics.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=rumble%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rumble/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('rumble/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("rumble/trending", {});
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
	result, err := c.Run(ctx, "rumble/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/rumble/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Provides compatibility with period for trending. Allowed values are today, this-week, this-month, this-year, and all. Specific YYYY-MM-DD date strings are not accepted.  |
| `sort` | string |  | Sets the raw sort order for trending. Allowed values are views (default), rumbles, date, and duration. Other values such as newest or popular are not used and fall back to views.  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `period` | string |  | Sets the time window for trending. Allowed values are today, this-week (default), this-month, this-year, and all. Takes precedence over date.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

Retrieve trending videos from Rumble across specified time windows such as today, this week, or all time. The endpoint accepts filters for time period, sort metric, and page size. It returns video metadata, viewer counts, channel statistics, and pagination tokens.

### Use cases

- Track breakout videos and viral content on Rumble over the past week.
- Monitor active live streams that are currently gaining viewership.
- Analyze channel follower numbers and engagement ratios for top-performing creators.
- Audit trending topics and tags associated with high-ranking platform videos.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/rumble/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Provides compatibility with period for trending. Allowed values are today, this-week, this-month, this-year, and all. Specific YYYY-MM-DD date strings are not accepted. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `period` | string | No | Sets the time window for trending. Allowed values are today, this-week (default), this-month, this-year, and all. Takes precedence over date. |
| `sort` | string | No | Sets the raw sort order for trending. Allowed values are views (default), rumbles, date, and duration. Other values such as newest or popular are not used and fall back to views. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 10,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "rumble",
  "results": [
    {
      "author_followers": 137694,
      "author_name": "Flyover Conservatives",
      "author_url": "https://rumble.com/c/FlyoverConservatives",
      "author_verified": true,
      "comment_count": 2,
      "dislike_count": 2,
      "duration_sec": 0,
      "duration_seconds": 0,
      "id": "v7kjfnw",
      "is_live": true,
      "is_monetized": true,
      "is_short": false,
      "like_count": 77,
      "platform": "rumble",
      "posted_at": "2026-12-25T23:17:15+00:00",
      "revenue": 0,
      "tags": [
        "flyover"
      ],
      "thumbnail_url": "https://hugh.cdn.rumble.cloud/video/fwe2/65/s8/1/W/v/o/7/Wvo7A.OvCc-small-REWIND-The-Flyover-Show-24-..jpg",
      "title": "REWIND: Bill Federer + Mason Cain + Joel Lambert + Prophetic Report | The Flyover Show 24-Hour Marathon",
      "url": "https://rumble.com/v7kjfnw-rewind-the-flyover-show-24-hour-marathon.html",
      "view_count": 28832,
      "vote_score": 75,
      "watching_now": 167
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the Rumble video. |
| `results[].title` | The title of the video. |
| `results[].url` | The web URL to view the video on Rumble. |
| `results[].author_name` | The display name of the channel that uploaded the video. |
| `results[].view_count` | Total number of views recorded for the video. |
| `results[].like_count` | Total number of likes or rumbles received by the video. |
| `results[].is_live` | Boolean indicator showing whether the video is an active live broadcast. |
| `results[].watching_now` | Current number of concurrent viewers for live broadcasts. |
| `pagination.has_more` | Boolean flag indicating whether additional pages of results exist. |
| `next_page_token` | Opaque token to pass into subsequent requests to fetch the next page of results. |

### Notes

- The `period` parameter takes precedence over `date`, and both only accept `today`, `this-week`, `this-month`, `this-year`, or `all`.
- Valid values for `sort` are `views`, `rumbles`, `date`, and `duration`; other values fall back to `views`.
- To view subsequent results, pass the `next_page_token` into `page_token` with all other query parameters kept identical.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/rumble/trending.json`](../../../catalog/models/rumble/trending.json) · Store page: https://www.sandbase.ai/model/rumble/trending
