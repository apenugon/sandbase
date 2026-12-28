# Maoyan Cinema Showtimes and Prices API: pricing, parameters and code examples

`maoyan/cinema-detail` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fcinema-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up showtimes, ticket rates, movie schedules, and snack deals for a specified Maoyan cinema.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcinema-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fcinema-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/cinema-detail", "cinema_id": "26171"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/cinema-detail', {'cinema_id': '26171'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/cinema-detail", {
  "cinema_id": "26171"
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
	result, err := c.Run(ctx, "maoyan/cinema-detail", sandbase.Params{
		"cinema_id": "26171",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/cinema-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `movie_id` | string |  | Optional: keep only this film's showtimes, as a film ID or link in the same forms as on movie_detail; movies is empty when the cinema is not showing it.  |
| `cinema_id` | string | yes | A Maoyan cinema ID (the id on cinemas and movie_cinemas rows, such as 26171) or a cinema link such as https://m.maoyan.com/shows/26171 or https://www.maoyan.com/cinema/26171. Other forms are rejected before any charge;…  |

## Details

Returns comprehensive details for a specific theater on Maoyan, including its address, geographic coordinates, and contact numbers. It lists every scheduled movie with hall names, languages, and pricing tiers such as standard, original, and member rates. You can supply a cinema identifier or direct link, with an optional filter for a specific film.

### Use cases

- Compare ticket rates and member discounts across showtimes at a designated theater.
- Verify hall specifications, formats, and start times for specific movie screenings.
- Retrieve cinema contact numbers, physical addresses, and map coordinates for venue listings.
- Check available concession packages and snack combos sold at the cinema.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/cinema-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"cinema_id": "26171"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cinema_id` | string | Yes | A Maoyan cinema ID (the id on cinemas and movie_cinemas rows, such as 26171) or a cinema link such as https://m.maoyan.com/shows/26171 or https://www.maoyan.com/cinema/26171. Other forms are rejected before any charge; a cinema Maoyan does not have returns an empty result. |
| `movie_id` | string | No | Optional: keep only this film's showtimes, as a film ID or link in the same forms as on movie_detail; movies is empty when the cinema is not showing it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cinema_detail",
  "platform": "maoyan",
  "results": {
    "address": "新津区五津镇泰晖城市之星2幢2层202室",
    "collected_at": "2026-12-27T08:41:13+00:00",
    "id": "26171",
    "is_on_sale": true,
    "latitude": 30.41,
    "longitude": 103.81,
    "meituan_poi_id": "189470294",
    "movie_count": 17,
    "movies": [
      {
        "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429581425c14d25ced8185c7ed8d10d6fc0a.jpeg?imageMogr2/quality/80",
        "description_label": "151分钟 | 动作 | 小罗伯特·唐尼",
        "duration_sec": 9060,
        "id": "1474442",
        "show_count": 63,
        "shows": [
          {
            "currency": "CNY",
            "format_label": "2D",
            "hall_name": "3楼成都银行厅巨幕（8周年庆特惠）",
            "id": "202612270019661",
            "is_next_day": false,
            "is_on_sale": true,
            "language": "原版",
            "member_card_label": "影城卡",
            "member_price": 15.9,
            "original_price": 19.9,
            "price": 19.9,
            "price_status": "ok",
            "price_suffix_label": "起",
            "show_date": "2026-12-27",
            "start_time_label": "16:50",
            "starts_at": "2026-12-27T08:50:00+00:00"
          }
        ],
        "title": "复仇者联盟5",
        "wish_count": 1493793
      }
    ],
    "name": "中影千幕影城（新津店）",
    "phones": [
      "028-82580967"
    ],
    "platform": "maoyan",
    "show_count": 117,
    "snack_deals": [
      {
        "currency": "CNY",
        "id": "100172798",
        "image_url": "https://img.meituan.net/maoyaneticketimage/d8e207f19995e73e4c1e5f1f322f412624148.jpg@750w_750h_2e",
        "people_count": 2,
        "price": 30.8,
        "sales_count": 2620,
        "sales_count_label": "已售2620",
        "tag_label": "HOT",
        "title": "中桶爆米花×1桶、中杯可口可乐×2杯"
      }
    ],
    "url": "https://m.maoyan.com/shows/26171"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.address` | Physical street address of the cinema. |
| `results.latitude` | Latitude coordinate of the cinema using China's GCJ-02 datum. |
| `results.longitude` | Longitude coordinate of the cinema using China's GCJ-02 datum. |
| `results.movies[].title` | Name of the film scheduled at the cinema. |
| `results.movies[].shows[].hall_name` | Auditorium or theater room name hosting the screening. |
| `results.movies[].shows[].starts_at` | Screening start timestamp formatted in UTC. |
| `results.movies[].shows[].price` | Current baseline ticket price for the screening in CNY. |
| `results.movies[].shows[].member_price` | Discounted ticket price available to theater cardholders. |
| `results.snack_deals[].title` | Name and item breakdown of the concession package. |

### Notes

- The cinema_id parameter accepts either a raw numeric ID or a complete Maoyan cinema URL.
- Passing movie_id limits the movies array to that specific film, returning an empty list if it is not screening.
- If a cinema does not exist on Maoyan, the endpoint returns an empty result.
- A screening with an unread rate displays price_status as unavailable and omits the numeric price value.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/cinema-detail.json`](../../../catalog/models/maoyan/cinema-detail.json) · Store page: https://www.sandbase.ai/model/maoyan/cinema-detail
