# Instagram Account Engagement Statistics API: pricing, parameters and code examples

`instagram/engagement` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fengagement#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up engagement metrics, posting schedules, and top-performing content for an Instagram profile based on recent posts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fengagement#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fengagement#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/engagement", "username": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/engagement', {'username': 'nasa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/engagement", {
  "username": "nasa"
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
	result, err := c.Run(ctx, "instagram/engagement", sandbase.Params{
		"username": "nasa",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/engagement` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `posts` | integer |  | How many of the account's latest posts engagement counts: an integer from 3 to 60, 24 if left out. Pinned posts are counted; the latest are taken by post time.  |
| `username` | string | yes | Identifies an Instagram account handle without the @ symbol or as a full profile URL. Used by profile, persona, user_posts, and reels to fetch account data, and by engagement to work out one account's engagement. The…  |

## Details

This endpoint returns engagement metrics such as average interactions, like counts, posting frequency, and media format breakdowns for an Instagram account. It requires an account username or URL, with an optional post sample size setting. The response also lists the account's top-performing posts and active posting hours.

### Use cases

- Evaluate an influencer's average interactions and engagement rate before starting a campaign.
- Identify optimal posting windows by analyzing an account's top posting hours in UTC.
- Inspect the media mix ratio across carousels, standard images, and reels for competitor benchmarks.
- Review top-performing posts to analyze captions and engagement drivers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/engagement" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Identifies an Instagram account handle without the @ symbol or as a full profile URL. Used by profile, persona, user_posts, and reels to fetch account data, and by engagement to work out one account's engagement. The followers action returns only total follower counts, whereas followers_list and following_list return account lists. |
| `posts` | integer | No | How many of the account's latest posts engagement counts: an integer from 3 to 60, 24 if left out. Pinned posts are counted; the latest are taken by post time. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "engagement",
  "platform": "instagram",
  "results": {
    "avg_comment_count": 1993.4,
    "avg_interactions": 457326.2,
    "avg_like_count": 455332.8,
    "avg_view_count": 4695297,
    "display_name": "NASA",
    "engagement_rate": 0.4381,
    "follower_count": 104397165,
    "is_verified": true,
    "media_mix": {
      "carousel": 6,
      "image": 11,
      "reel": 7
    },
    "median_interactions": 386076.5,
    "median_like_count": 384853,
    "period_end": "2026-12-25T15:30:00+00:00",
    "period_start": "2026-12-04T17:45:00+00:00",
    "platform": "instagram",
    "posts_by_hour_utc": [
      0
    ],
    "posts_by_weekday_utc": [
      1
    ],
    "posts_per_week": 8,
    "sample_size": 24,
    "top_hours_utc": [
      16
    ],
    "top_posts": [
      {
        "comment_count": 7682,
        "interactions": 1781726,
        "like_count": 1774044,
        "posted_at": "2026-12-25T15:30:00+00:00",
        "text": "Merry Christmas from NASA—and the universe! 🎄\n\nThis cosmic Christmas tree is a star cluster located about 2,500 light-years from Earth, phot",
        "url": "https://www.instagram.com/p/DhV6BgVjfta/"
      }
    ],
    "url": "https://www.instagram.com/nasa/",
    "username": "nasa"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.engagement_rate` | Calculated interaction rate based on interactions per post relative to follower count. |
| `results.avg_interactions` | Average number of total interactions across the sampled posts. |
| `results.follower_count` | Total follower count of the target account. |
| `results.media_mix` | Distribution of post types across carousel, image, and reel formats in the sample. |
| `results.posts_per_week` | Estimated average number of posts made per week during the sample period. |
| `results.top_hours_utc[]` | Hours of the day in UTC when the account posts most frequently. |
| `results.top_posts[].interactions` | Total combined count of likes and comments for the post. |
| `results.top_posts[].url` | Direct URL to the post on Instagram. |

### Notes

- The username field accepts either a plain handle without the @ symbol or a full profile URL.
- The posts parameter accepts an integer between 3 and 60, defaulting to 24 when not provided.
- Pinned posts are included in the sample, which selects posts in order of publication time.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/engagement.json`](../../../catalog/models/instagram/engagement.json) · Store page: https://www.sandbase.ai/model/instagram/engagement
