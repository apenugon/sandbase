# Bilibili Event Sessions and Tickets API: pricing, parameters and code examples

`bilibili/event-detail` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fevent-detail#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Retrieve session details, venue information, and ticket tiers for a specific Bilibili event using its identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fevent-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fevent-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/event-detail", "event_id": "1007453"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/event-detail', {'event_id': '1007453'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/event-detail", {
  "event_id": "1007453"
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
	result, err := c.Run(ctx, "bilibili/event-detail", sandbase.Params{
		"event_id": "1007453",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/event-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event_id` | string | yes | Event ID, the id of an events row, or a link such as https://show.bilibili.com/platform/detail.html?id=1007453. An event that does not exist or was taken down returns an empty result.  |

## Details

This endpoint returns detailed event data from Bilibili, including location coordinates, session schedules, and ticket tier statuses. It accepts a numeric event identifier or a full event detail link. Events that do not exist or have been taken down return an empty result.

### Use cases

- Track ticket availability and sales status across different sessions of an exhibition.
- Collect venue geographic coordinates and street addresses to map event locations.
- Monitor attendee interest trends using event wish list counters.
- Verify event dates alongside ticket sale window timelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/event-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "1007453"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | Event ID, the id of an events row, or a link such as https://show.bilibili.com/platform/detail.html?id=1007453. An event that does not exist or was taken down returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "event_detail",
  "platform": "bilibili",
  "results": {
    "address": "金山南路影视城",
    "banner_url": "https://i0.hdslb.com/bfs/openplatform/202611/j5GUNSow1793695474_1793695474908.jpg",
    "category": "漫展",
    "city": "苏州",
    "cover_url": "https://i1.hdslb.com/bfs/openplatform/202611/TKwaO5Jy1793695450_1793695450648.jpg",
    "currency": "CNY",
    "date_label": "2027.01.02-01.03（以现场为准）",
    "duration_label": "以现场时间为准",
    "ended_at": "2027-01-03T09:00:00+00:00",
    "id": "1007453",
    "latitude": 31.276684,
    "longitude": 120.516779,
    "platform": "bilibili",
    "price_max": 158,
    "price_min": 68,
    "province": "江苏",
    "sale_ended_at": "2027-01-03T07:59:59+00:00",
    "sale_started_at": "2026-11-02T16:00:00+00:00",
    "sale_status": "预售中",
    "sales_dates": [
      "2027-01-02"
    ],
    "started_at": "2027-01-02T02:00:00+00:00",
    "tickets": [
      {
        "currency": "CNY",
        "is_on_sale": true,
        "name": "早鸟票",
        "price": 60,
        "sale_ended_at": "2027-01-01T15:59:59+00:00",
        "sale_started_at": "2026-11-02T16:00:00+00:00",
        "sale_status": "已售罄",
        "screen_id": "1037689",
        "screen_name": "1月2日",
        "ticket_id": "967895"
      }
    ],
    "title": "苏州·ICOMEACG二次元跨年盛典",
    "url": "https://show.bilibili.com/platform/detail.html?id=1007453",
    "venue_id": "3838",
    "venue_name": "木渎影视城会展中心",
    "wish_count": 11421
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Full name of the event. |
| `results.venue_name` | Name of the venue hosting the event. |
| `results.address` | Street address where the event takes place. |
| `results.latitude` | Geographic latitude coordinate of the venue. |
| `results.longitude` | Geographic longitude coordinate of the venue. |
| `results.started_at` | Timestamp indicating when the event begins. |
| `results.wish_count` | Total count of users who marked the event on their wish list. |
| `results.tickets[].name` | Title or tier classification of the ticket. |
| `results.tickets[].price` | Face value amount of the ticket tier. |
| `results.tickets[].sale_status` | Current sales status string for the ticket tier. |

### Notes

- Accepts either a standalone numeric event ID or a complete Bilibili show detail URL.
- Returns an empty result object when the specified event does not exist or was taken down.
- The tickets array is empty when Bilibili lists no tickets, such as for cancelled events.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/event-detail.json`](../../../catalog/models/bilibili/event-detail.json) · Store page: https://www.sandbase.ai/model/bilibili/event-detail
