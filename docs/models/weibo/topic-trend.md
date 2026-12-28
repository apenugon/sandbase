# Weibo Topic Activity Trends API: pricing, parameters and code examples

`weibo/topic-trend` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Ftopic-trend#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get time-series engagement metrics for a Weibo topic, including reads, discussions, interactions, and original posts broken down into periodic intervals.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftopic-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftopic-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/topic-trend", "topic": "圣诞节"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/topic-trend', {'topic': '圣诞节'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/topic-trend", {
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
	result, err := c.Run(ctx, "weibo/topic-trend", sandbase.Params{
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

Same call via the path form: `POST /v1/api/weibo/topic-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `topic` | string | yes | Name of a Weibo topic for topic_info and topic_trend, with or without #, written exactly as on Weibo, or the topic's search page link. An unrecognized value returns 422.  |
| `time_range` | string |  | Period for topic_trend and keyword_trend: 24h (default, one slot per hour), 1h (one slot per 10 minutes), 7d or 30d (one slot per day). An unknown value returns 422.  |

## Details

This endpoint returns historical activity metrics for a specific Weibo topic across configurable time intervals. It details read counts, discussions, interactions, and original posts per slot across periods ranging from one hour to thirty days. Requests require an exact topic name or search URL, with optional filters for time span and entry limits.

### Use cases

- Track hourly discussion and read volume spikes during a live event or breaking news cycle.
- Measure engagement decay and interaction longevity for a brand campaign across 7-day or 30-day windows.
- Compare original post generation against general interaction volume to assess user participation depth.
- Detect ongoing viral momentum by inspecting the most recent partial time slot.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/topic-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic": "圣诞节"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic` | string | Yes | Name of a Weibo topic for topic_info and topic_trend, with or without #, written exactly as on Weibo, or the topic's search page link. An unrecognized value returns 422. |
| `time_range` | string | No | Period for topic_trend and keyword_trend: 24h (default, one slot per hour), 1h (one slot per 10 minutes), 7d or 30d (one slot per day). An unknown value returns 422. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_trend",
  "count": 24,
  "platform": "weibo",
  "results": [
    {
      "discuss_count": 653,
      "interaction_count": 4436,
      "is_partial": false,
      "original_post_count": 34,
      "platform": "weibo",
      "read_count": 573056,
      "time_label": "00:00",
      "ts": "2026-12-26T16:00:00+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of time intervals returned in the response. |
| `results[].discuss_count` | Number of discussions logged for the topic during the time slot. |
| `results[].interaction_count` | Total user interactions, including likes and comments, during the time slot. |
| `results[].is_partial` | Indicates whether the time interval is currently in progress and still collecting data. |
| `results[].original_post_count` | Number of unique, original posts added to the topic in the time slot. |
| `results[].read_count` | Number of topic views or reads accumulated during the interval. |
| `results[].time_label` | Display label showing the hour or date of the interval. |
| `results[].ts` | ISO 8601 timestamp representing the start of the time interval. |

### Notes

- Topics can be specified with or without leading and trailing '#' symbols, or by providing the topic search URL.
- Available time_range values are 1h (six 10-minute slots), 24h (24 hourly slots, default), 7d (seven daily slots), and 30d (thirty daily slots).
- If the topic has zero activity across the requested window or does not exist, the results array is empty.
- The limit parameter truncates the number of returned intervals to the specified positive integer.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/topic-trend.json`](../../../catalog/models/weibo/topic-trend.json) · Store page: https://www.sandbase.ai/model/weibo/topic-trend
