# Threads Engagement Statistics API: pricing, parameters and code examples

`threads/engagement` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fengagement#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get aggregate interaction metrics, posting frequency, and top-performing posts for a Threads profile using their handle or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fengagement#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fengagement#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/engagement", "username": "zuck"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/engagement', {'username': 'zuck'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/engagement", {
  "username": "zuck"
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
	result, err := c.Run(ctx, "threads/engagement", sandbase.Params{
		"username": "zuck",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/engagement` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `posts` | integer |  | How many of the account's latest posts engagement uses: an integer from 3 to 50, default 20.  |
| `username` | string | yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not…  |

## Details

This endpoint returns engagement metrics for a specified Threads user based on their recent posts. It calculates averages for comments, likes, reposts, and quotes alongside posting frequency and media distribution. Requests require a profile handle or profile URL and optionally accept a post sample count between 3 and 50.

### Use cases

- Assess an influencer's audience interaction rate before launching a sponsorship campaign.
- Benchmark competitor performance across like counts, comment volumes, and sharing habits.
- Analyze which media formats yield higher interaction numbers for a given profile.
- Track posting frequency and optimal active hours for content strategy planning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/engagement" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "zuck"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not accept full profile URLs; user_replies, user_media, user_reposts, followers_list, following_list and engagement also accept a profile link such as https://www.threads.com/@mosseri. The followers action returns aggregate follower counts; use followers_list and following_list for the accounts themselves. |
| `posts` | integer | No | How many of the account's latest posts engagement uses: an integer from 3 to 50, default 20. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "engagement",
  "platform": "threads",
  "results": {
    "avg_comment_count": 1090.8,
    "avg_interactions": 30672,
    "avg_like_count": 28716.7,
    "avg_quote_count": 60,
    "avg_repost_count": 298.9,
    "avg_share_count": 505.6,
    "display_name": "Mark Zuckerberg",
    "engagement_rate": 0.4711,
    "follower_count": 6510279,
    "is_verified": true,
    "media_mix": {
      "carousel": 5,
      "image": 3,
      "text": 8,
      "video": 4
    },
    "median_interactions": 3685,
    "median_like_count": 2755,
    "period_end": "2026-12-17T19:58:18+00:00",
    "period_start": "2026-09-15T23:01:39+00:00",
    "platform": "threads",
    "posts_by_hour_utc": [
      1
    ],
    "posts_by_weekday_utc": [
      1
    ],
    "posts_per_week": 1.5,
    "sample_size": 20,
    "top_hours_utc": [
      16
    ],
    "top_posts": [
      {
        "comment_count": 10639,
        "interactions": 482752,
        "like_count": 461095,
        "posted_at": "2026-12-17T19:58:18+00:00",
        "quote_count": 395,
        "repost_count": 2762,
        "share_count": 7861,
        "text": "Welcome baby Leo! ❤️",
        "url": "https://www.threads.com/@zuck/post/DhD-7YKEjlC"
      }
    ],
    "url": "https://www.threads.com/@zuck",
    "username": "zuck"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.engagement_rate` | The calculated ratio of user interactions relative to the follower count over the sampled posts. |
| `results.avg_interactions` | The average number of total interactions across all sampled posts. |
| `results.avg_like_count` | The average number of likes received per post across the sample. |
| `results.follower_count` | The total number of followers following this Threads account. |
| `results.media_mix` | The breakdown of sampled posts categorized by format, such as image, video, carousel, and text. |
| `results.posts_per_week` | The calculated average number of posts the user shares per week. |
| `results.sample_size` | The total number of recent posts analyzed to generate the metrics. |
| `results.top_posts[]` | A list of the highest-performing posts identified within the sample. |
| `results.top_posts[].interactions` | The total combined count of likes, replies, quotes, reposts, and shares for the specific post. |

### Notes

- The username parameter accepts a raw handle, a handle with a leading @ symbol, or a full profile URL.
- The posts parameter controls the sample size and only accepts integer values ranging from 3 to 50, defaulting to 20.
- Time stamps and hourly posting frequencies are reported in UTC.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/engagement.json`](../../../catalog/models/threads/engagement.json) · Store page: https://www.sandbase.ai/model/threads/engagement
