# Maoyan Real-Time Box Office API: pricing, parameters and code examples

`maoyan/box-office-realtime` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fbox-office-realtime#inspect)

**Price:** $0.111584 per run in this example (actual price may vary) · **Modes:** sync

Get current real-time mainland China theatrical box office charts and market totals from Maoyan Pro.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.111584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.111584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fbox-office-realtime#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fbox-office-realtime#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/box-office-realtime"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/box-office-realtime', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/box-office-realtime", {});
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
	result, err := c.Run(ctx, "maoyan/box-office-realtime", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/box-office-realtime` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | box (default) ranks by box office, highest first; split_box ranks by split box office.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns real-time box office statistics for all films showing in mainland China today. Responses include per-movie revenue, screening counts, attendance metrics, and overall market aggregates. Optional parameters allow sorting by standard or split box office and limiting the number of returned rows.

### Use cases

- Track daily box office revenue and theatrical rankings for films screening in China.
- Monitor real-time theatre attendance, seat occupancy rates, and screening counts.
- Analyze market share distribution between standard box office and net split revenue.
- Display current industry-wide theatrical gross totals alongside film performance tables.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/box-office-realtime" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sort` | string | No | box (default) ranks by box office, highest first; split_box ranks by split box office. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "box_office_realtime",
  "count": 124,
  "platform": "maoyan",
  "results": [
    {
      "avg_viewers_per_show": 2.8,
      "box_office": 23312752.79,
      "box_office_share_percent": 60.5,
      "box_office_total": 992000000,
      "box_office_total_label": "9.92亿",
      "collected_at": "2026-12-27T08:41:26+00:00",
      "currency": "CNY",
      "date": "2026-12-27",
      "day_status": "realtime",
      "days_released": 12,
      "earliest_date": "2025-12-27",
      "latest_date": "2027-02-25",
      "market_box_office": 38509000,
      "market_box_office_label": "3850.9万",
      "market_show_count": 360000,
      "market_show_count_label": "36.0万",
      "market_split_box_office": 35148000,
      "market_split_box_office_label": "3514.8万",
      "market_title_label": "实时大盘",
      "market_viewer_count": 937000,
      "market_viewer_count_label": "93.7万",
      "movie_id": "1474442",
      "platform": "maoyan",
      "rank": 1,
      "release_label": "上映12天",
      "seat_occupancy_percent": 1.9,
      "show_count": 187429,
      "show_share_percent": 52.1,
      "split_box_office": 21134846.55,
      "split_box_office_share_percent": 60.1,
      "split_box_office_total": 896000000,
      "split_box_office_total_label": "8.96亿",
      "title": "复仇者联盟5",
      "total_count": 124,
      "updated_at": "2026-12-27T08:41:25+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].movie_id` | Unique identifier assigned to the film on Maoyan. |
| `results[].title` | Title of the film. |
| `results[].rank` | Numerical position of the film on today's chart, starting at 1. |
| `results[].box_office` | Current daily gross box office revenue earned by the film in Chinese yuan. |
| `results[].split_box_office` | Current daily box office revenue in Chinese yuan after deducting service fees. |
| `results[].box_office_share_percent` | Percentage of the total daily theatrical market gross earned by this film. |
| `results[].show_count` | Total number of scheduled screenings for the film on this date. |
| `results[].seat_occupancy_percent` | Average seat occupancy percentage across all screenings for the film. |
| `results[].market_box_office` | Total aggregated daily box office revenue across the entire theatrical market in Chinese yuan. |
| `results[].updated_at` | Timestamp indicating when the platform refreshed the underlying chart figures. |

### Notes

- Results refresh roughly once per minute as real-time admissions accumulate throughout the day.
- The sort parameter accepts 'box' for total gross or 'split_box' for revenue excluding booking fees.
- No pagination is supported; the limit parameter only truncates the returned item count.

### Pricing

$0.111584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/box-office-realtime.json`](../../../catalog/models/maoyan/box-office-realtime.json) · Store page: https://www.sandbase.ai/model/maoyan/box-office-realtime
