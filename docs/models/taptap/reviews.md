# TapTap Game Reviews API: pricing, parameters and code examples

`taptap/reviews` · data API · TapTap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/taptap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=taptap%2Freviews#inspect)

**Price:** $0.022563 per run in this example (actual price may vary) · **Modes:** sync

Get player reviews for a TapTap game by providing a game ID or page link. Returns review text, scores, playtime, device details, and attached images.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.022563 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.022563)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=taptap%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=taptap%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taptap/reviews", "app_id": "168332"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taptap/reviews', {'app_id': '168332'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("taptap/reviews", {
  "app_id": "168332"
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
	result, err := c.Run(ctx, "taptap/reviews", sandbase.Params{
		"app_id": "168332",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/taptap/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Which reviews: hot (default), newest or play_time (most hours played).  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `app_id` | string | yes | Game number, such as 168332, or the game's taptap.cn link.  |

## Details

This endpoint delivers player reviews for a designated TapTap title. It requires a TapTap game ID or store link, with optional sorting by popular reviews, newest submissions, or highest playtime. Responses contain review text, ratings, device models, and recorded play duration.

### Use cases

- Analyze player sentiment and feedback on recent game patches.
- Identify hardware performance issues by reviewing user device models alongside complaint text.
- Evaluate impressions from core audiences by sorting reviews by highest playtime.
- Track community reactions over time by sorting by newest reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taptap/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "168332"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | Game number, such as 168332, or the game's taptap.cn link. |
| `sort` | string | No | Which reviews: hot (default), newest or play_time (most hours played). |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 10,
  "platform": "taptap",
  "results": [
    {
      "app_id": "168332",
      "author_name": "风在发端",
      "device": "华为Mate 70 Pro+",
      "helpful_count": 0,
      "image_urls": [],
      "platform": "taptap",
      "posted_at": "2026-12-26T00:25:13+00:00",
      "rating": 5,
      "rating_scale": 10,
      "review_id": "885803085606159833",
      "text": "旅行者，当你重新踏上旅途之后，一定要记得旅途本身的意义。提瓦特的飞鸟、诗歌和城邦，女皇、愚人和怪物……都是你旅途的一部分。终点并不意味着一切。在抵达终点之前，用你的眼睛，多多观察这个世界吧！\n这是一个世界，适合慢慢体验，不要为了几颗原石，而无视了旅途中的美景和好故事！"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of reviews returned in the response array. |
| `results[].author_name` | Username of the player who left the review. |
| `results[].device` | Hardware device or phone model used by the player. |
| `results[].helpful_count` | Count of upvotes marking the review as helpful. |
| `results[].image_urls[]` | Direct URLs for screenshots or images attached to the review. |
| `results[].played_minutes` | Recorded time the reviewer played the game, measured in minutes. |
| `results[].posted_at` | Timestamp indicating when the review was submitted, in ISO 8601 format. |
| `results[].rating` | Numerical score given to the game by the reviewer. |
| `results[].text` | Full text body of the player review. |

### Notes

- The app_id parameter accepts either a raw numerical ID or a full taptap.cn game URL.
- Supported sort values are hot, newest, and play_time.
- The played_minutes attribute is optional and only appears if the player logged tracked time.
- The limit parameter caps the returned array size but does not fetch additional pages.

### Pricing

$0.022563 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/taptap/reviews.json`](../../../catalog/models/taptap/reviews.json) · Store page: https://www.sandbase.ai/model/taptap/reviews
