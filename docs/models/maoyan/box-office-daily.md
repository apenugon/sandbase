# Maoyan Daily Box Office Chart API: pricing, parameters and code examples

`maoyan/box-office-daily` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fbox-office-daily#inspect)

**Price:** $0.159583 per run in this example (actual price may vary) · **Modes:** sync

List the daily mainland China theatrical box office rankings, revenue shares, and market totals for a specified date. Accepts a date parameter ranging from one year past to 60 days ahead.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.159583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.159583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fbox-office-daily#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fbox-office-daily#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/box-office-daily", "date": "2026-12-15"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/box-office-daily', {'date': '2026-12-15'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/box-office-daily", {
  "date": "2026-12-15"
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
	result, err := c.Run(ctx, "maoyan/box-office-daily", sandbase.Params{
		"date": "2026-12-15",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/box-office-daily` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | The day, a Beijing-time date YYYY-MM-DD from a year ago to 60 days ahead; days after today give the presale box office so far.  |
| `sort` | string |  | box (default) ranks by box office, highest first; split_box ranks by split box office.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Retrieve the mainland China box office chart for a single calendar day from Maoyan Pro. Each record provides movie rankings, revenue, screen share, and market-wide totals. Input a Beijing-time date up to one year ago for historical performance or up to 60 days in advance for presale metrics.

### Use cases

- Track daily movie revenue and market share across mainland China theaters.
- Monitor advance ticket presales for upcoming film releases up to 60 days ahead.
- Compare theatrical revenue before and after ticketing platform service fee deductions.
- Evaluate screening allocation efficiency by comparing show share against seat occupancy.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/box-office-daily" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-12-15"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | Yes | The day, a Beijing-time date YYYY-MM-DD from a year ago to 60 days ahead; days after today give the presale box office so far. |
| `sort` | string | No | box (default) ranks by box office, highest first; split_box ranks by split box office. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "box_office_daily",
  "count": 160,
  "platform": "maoyan",
  "results": [
    {
      "avg_viewers_per_show": 2.6,
      "box_office": 4338734.57,
      "box_office_share_percent": 28.8,
      "box_office_total": 52287000,
      "box_office_total_label": "5228.7万",
      "collected_at": "2026-12-27T08:41:25+00:00",
      "currency": "CNY",
      "date": "2026-12-15",
      "day_status": "closed",
      "days_released": 4,
      "earliest_date": "2025-12-27",
      "latest_date": "2027-02-25",
      "market_box_office": 15057000,
      "market_box_office_label": "1505.7万",
      "market_show_count": 317000,
      "market_show_count_label": "31.7万",
      "market_split_box_office": 13846000,
      "market_split_box_office_label": "1384.6万",
      "market_title_label": "当日大盘",
      "market_viewer_count": 399000,
      "market_viewer_count_label": "39.9万",
      "movie_id": "1873759",
      "platform": "maoyan",
      "rank": 1,
      "release_label": "上映4天",
      "seat_occupancy_percent": 1.7,
      "show_count": 45678,
      "show_share_percent": 14.4,
      "split_box_office": 4219875.41,
      "split_box_office_share_percent": 30.4,
      "split_box_office_total": 49215000,
      "split_box_office_total_label": "4921.5万",
      "title": "王俊凯“当·潮汐漫溢”演唱会",
      "total_count": 160,
      "updated_at": "2026-12-27T08:41:24+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Position of the movie on the daily box office chart starting from 1. |
| `results[].title` | Chinese title of the film. |
| `results[].box_office` | Daily gross box office earnings in Chinese yuan down to the fen. |
| `results[].box_office_share_percent` | Percentage share of total market box office revenue generated by the movie on that date. |
| `results[].split_box_office` | Daily net theatrical revenue in yuan after deducting platform service fees. |
| `results[].show_count` | Total number of scheduled screenings for the film on that date. |
| `results[].seat_occupancy_percent` | Average percentage of theater seats filled per screening. |
| `results[].market_box_office` | Overall mainland China market gross box office total in yuan for the day. |
| `results[].day_status` | Status indicator for the day, such as closed for past dates or presale for upcoming dates. |

### Notes

- The date parameter requires Beijing-time format YYYY-MM-DD from one year ago to 60 days in the future.
- All records for the given date are returned in a single response without pagination.
- Dates with no theatrical data return an empty results list.
- The limit parameter restricts the maximum count of returned entries but does not fetch additional records beyond the daily chart.

### Pricing

$0.159583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/box-office-daily.json`](../../../catalog/models/maoyan/box-office-daily.json) · Store page: https://www.sandbase.ai/model/maoyan/box-office-daily
