# Bilibili Ticketed Events API: pricing, parameters and code examples

`bilibili/events` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fevents#inspect)

**Price:** $0.019188 per run in this example (actual price may vary) · **Modes:** sync

List upcoming shows, conventions, exhibitions, and themed venues from Bilibili's ticket shop. Filter listings across China by city code and event category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fevents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fevents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/events', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/events", {});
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
	result, err := c.Run(ctx, "bilibili/events", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city_id` | string |  | Six-digit code of a Chinese city or province; leave it out for the whole country. 310000 Shanghai, 110000 Beijing, 440100 Guangzhou, 440300 Shenzhen, 330100 Hangzhou, 510100 Chengdu, 500000 Chongqing. The city_id of a…  |
| `event_type` | string |  | all (default), performance, exhibition (exhibitions and conventions) or local_life (themed restaurants and other local activities).  |

## Details

This endpoint returns the first 16 ticketed events listed on Bilibili in default ranking order. You can filter results by six-digit Chinese administrative region code and category type, such as performances, exhibitions, and local activities. Each record includes event metadata, venue coordinates, dates, and ticket price ranges in CNY.

### Use cases

- Track upcoming anime conventions and gaming exhibitions across specific Chinese cities.
- Map offline promotional venues and themed pop-up cafes using venue geographic coordinates.
- Monitor ticket sale schedules and availability status for live stage performances.
- Analyze user interest levels across offline events using wishlist counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | No | Six-digit code of a Chinese city or province; leave it out for the whole country. 310000 Shanghai, 110000 Beijing, 440100 Guangzhou, 440300 Shenzhen, 330100 Hangzhou, 510100 Chengdu, 500000 Chongqing. The city_id of a row works too. |
| `event_type` | string | No | all (default), performance, exhibition (exhibitions and conventions) or local_life (themed restaurants and other local activities). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "events",
  "count": 16,
  "platform": "bilibili",
  "results": [
    {
      "category": "其他活动",
      "city": "长春市",
      "city_id": "220100",
      "cover_url": "https://i1.hdslb.com/bfs/openplatform/202612/QpCnlbmw1798013000_1798013000732.jpg",
      "currency": "CNY",
      "date_label": "2027.01.01 - 01.02",
      "district": "二道区",
      "id": "1009325",
      "is_exclusive": true,
      "is_free": false,
      "latitude": 43.895288,
      "longitude": 125.384976,
      "platform": "bilibili",
      "price_max": 20,
      "price_min": 20,
      "sale_ended_at": "2027-01-02T07:59:59+00:00",
      "sale_started_at": "2026-12-04T16:00:00+00:00",
      "sale_status": "预售中",
      "started_at": "2027-01-01T05:00:00+00:00",
      "tags": [
        "独家"
      ],
      "title": "【免费活动】长春·第十六届幻想动漫节",
      "url": "https://show.bilibili.com/platform/detail.html?id=1009325",
      "venue_id": "24083",
      "venue_name": "长拖1958文创园",
      "wish_count": 5
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of event items returned in the response. |
| `results[].id` | Unique identifier for the ticketed event. |
| `results[].title` | Title of the event. |
| `results[].category` | Event category, such as exhibitions, performances, or themed cafes. |
| `results[].city` | Name of the city where the event takes place. |
| `results[].venue_name` | Name of the venue hosting the event. |
| `results[].price_min` | Lowest ticket cost for the event in Chinese Yuan. |
| `results[].sale_status` | Current ticket sales phase, such as pre-sale. |
| `results[].wish_count` | Number of users who added the event to their wishlist. |

### Notes

- Returns up to 16 events per query in Bilibili's default display order.
- Omit city_id to retrieve listings nationwide across China.
- Accepted event_type values are all, performance, exhibition, and local_life.

### Pricing

$0.019188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/events.json`](../../../catalog/models/bilibili/events.json) · Store page: https://www.sandbase.ai/model/bilibili/events
