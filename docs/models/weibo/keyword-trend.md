# Weibo Keyword Trend Metrics API: pricing, parameters and code examples

`weibo/keyword-trend` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Fkeyword-trend#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get metric trends for a specific keyword on Weibo across custom time intervals. Requires a keyword and accepts an optional time window.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fkeyword-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Fkeyword-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/keyword-trend", "keyword": "瑞幸咖啡"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/keyword-trend', {'keyword': '瑞幸咖啡'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/keyword-trend", {
  "keyword": "瑞幸咖啡"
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
	result, err := c.Run(ctx, "weibo/keyword-trend", sandbase.Params{
		"keyword": "瑞幸咖啡",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/keyword-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | One word: a brand, product, person or industry term. For a #topic# use topic_trend. A word Weibo keeps no numbers for returns an empty result.  |
| `time_range` | string |  | Period for topic_trend and keyword_trend: 24h (default, one slot per hour), 1h (one slot per 10 minutes), 7d or 30d (one slot per day). An unknown value returns 422.  |

## Details

This endpoint returns engagement metrics over time for a keyword on Weibo, broken down into intervals such as 10-minute, hourly, or daily slots. It provides metrics including read counts, discussions, interactions, original posts, and video views. Users must provide a keyword and can optionally select a specific time range.

### Use cases

- Track hourly engagement spikes for a brand name during a campaign.
- Monitor daily discussion and interaction volume for an industry term over a month.
- Compare video view counts against read counts for a product launch keyword.
- Detect sudden changes in original post volume during breaking news events.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/keyword-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "瑞幸咖啡"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | One word: a brand, product, person or industry term. For a #topic# use topic_trend. A word Weibo keeps no numbers for returns an empty result. |
| `time_range` | string | No | Period for topic_trend and keyword_trend: 24h (default, one slot per hour), 1h (one slot per 10 minutes), 7d or 30d (one slot per day). An unknown value returns 422. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "keyword_trend",
  "count": 24,
  "platform": "weibo",
  "results": [
    {
      "discuss_count": 1057,
      "interaction_count": 4031,
      "is_partial": false,
      "original_post_count": 123,
      "platform": "weibo",
      "read_count": 6571779,
      "time_label": "00:00",
      "ts": "2026-12-26T16:00:00+00:00",
      "video_view_count": 18732
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed query action. |
| `count` | The total number of time slots returned in the response. |
| `results[].time_label` | The human-readable time label representing the slot. |
| `results[].ts` | The ISO 8601 timestamp marking the start of the interval. |
| `results[].read_count` | The total read count accumulated during the interval. |
| `results[].discuss_count` | The number of discussions generated during the interval. |
| `results[].interaction_count` | The total count of user interactions recorded in the interval. |
| `results[].original_post_count` | The number of original posts containing the keyword in the interval. |
| `results[].video_view_count` | The number of video plays recorded during the interval. |
| `results[].is_partial` | Indicates whether the interval is currently active and still accumulating metrics. |

### Notes

- Accepted values for time_range are 1h (10-minute slots), 24h (hourly slots, default), 7d (daily slots), and 30d (daily slots).
- Keywords that Weibo does not track return an empty results list.
- The latest slot typically sets is_partial to true because metric counting is still in progress.
- The limit parameter restricts the response to at most the specified number of time slots.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/keyword-trend.json`](../../../catalog/models/weibo/keyword-trend.json) · Store page: https://www.sandbase.ai/model/weibo/keyword-trend
