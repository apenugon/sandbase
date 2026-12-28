# Weibo Topic Metrics and Trending History API: pricing, parameters and code examples

`weibo/topic-info` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Ftopic-info#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get overall engagement metrics, author counts, and 30-day trending records for a specific Weibo topic.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftopic-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftopic-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/topic-info", "topic": "圣诞节"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/topic-info', {'topic': '圣诞节'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/topic-info", {
  "topic": "圣诞节"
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
	result, err := c.Run(ctx, "weibo/topic-info", sandbase.Params{
		"topic": "圣诞节",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/topic-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `topic` | string | yes | Name of a Weibo topic for topic_info and topic_trend, with or without #, written exactly as on Weibo, or the topic's search page link. An unrecognized value returns 422.  |

## Details

This endpoint returns statistical engagement data for a Weibo topic, including reads, discussions, interactions, and original posts across lifetime, 24-hour, and 30-day intervals. It also returns historical appearances and ranking data across Weibo hot search boards over the previous 30 days. A topic title or topic search URL is required.

### Use cases

- Track 24-hour and 30-day engagement velocity for public relations topics.
- Evaluate total reads and interactions across campaign hashtags on Weibo.
- Inspect leaderboard appearances and peak ranking positions on trending charts.
- Compare original author participation levels against total discussion volume.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/topic-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic": "圣诞节"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic` | string | Yes | Name of a Weibo topic for topic_info and topic_trend, with or without #, written exactly as on Weibo, or the topic's search page link. An unrecognized value returns 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_info",
  "platform": "weibo",
  "results": {
    "category": "其他",
    "cover_image_url": "https://wx1.sinaimg.cn/large/537b2c0dly8gxkca9dct7j20u00u041e.jpg",
    "current_ranks": [],
    "discuss_24h_count": 19099,
    "discuss_30d_count": 321000,
    "discuss_30d_count_label": "32.1万",
    "discuss_count": 23722427,
    "heat_level": 3,
    "heat_scores": [],
    "hot_search_records": [
      {
        "best_rank": 13,
        "board": "热搜榜",
        "delisted_at": "2026-12-25T02:50:00+00:00",
        "duration_minutes": 65,
        "is_listed": false,
        "listed_at": "2026-12-25T01:46:00+00:00"
      }
    ],
    "interaction_24h_count": 66000,
    "interaction_24h_count_label": "6.6万",
    "interaction_30d_count": 1003000,
    "interaction_30d_count_label": "100.3万",
    "interaction_count": 34737645,
    "media_count": 174,
    "original_author_count": 1025976,
    "original_post_24h_count": 594,
    "original_post_30d_count": 25000,
    "original_post_30d_count_label": "2.5万",
    "original_post_count": 1651209,
    "platform": "weibo",
    "read_24h_count": 9005359,
    "read_30d_count": 73411000,
    "read_30d_count_label": "7341.1万",
    "read_count": 13097464837,
    "star_level": 5,
    "title": "圣诞节",
    "url": "https://s.weibo.com/weibo?q=%23%E5%9C%A3%E8%AF%9E%E8%8A%82%23"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The name of the Weibo topic. |
| `results.read_count` | Total lifetime view count for the topic. |
| `results.discuss_24h_count` | Number of discussions recorded in the last 24 hours. |
| `results.interaction_30d_count` | Total interaction count across likes, comments, and reposts over the past 30 days. |
| `results.original_author_count` | Total count of unique users who shared original posts under this topic. |
| `results.hot_search_records[].board` | Name of the Weibo leaderboard where the topic appeared. |
| `results.hot_search_records[].best_rank` | Highest position the topic reached while listed on the board. |
| `results.hot_search_records[].duration_minutes` | Total duration in minutes the topic stayed on the board. |

### Notes

- Provide the topic parameter with or without the '#' prefix, or pass a full Weibo topic search URL.
- Numeric metrics ending with '_label' contain original Weibo display text, which rounds large values with Chinese units like '万'.
- Non-existent topics yield empty result fields, while invalid request inputs return status code 422.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/topic-info.json`](../../../catalog/models/weibo/topic-info.json) · Store page: https://www.sandbase.ai/model/weibo/topic-info
