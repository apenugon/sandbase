# Maoyan Cinemas Showing a Film API: pricing, parameters and code examples

`maoyan/movie-cinemas` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-cinemas#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List cinemas screening a specific film within a selected city for a given date. Filter by format, hall type, brand, district, and metro station.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmovie-cinemas#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmovie-cinemas#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/movie-cinemas", "movie_id": "1474442", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/movie-cinemas', {'movie_id': '1474442', 'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/movie-cinemas", {
  "movie_id": "1474442",
  "city_id": "1"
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
	result, err := c.Run(ctx, "maoyan/movie-cinemas", sandbase.Params{
		"movie_id": "1474442",
		"city_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/movie-cinemas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | The day, a Beijing-time date YYYY-MM-DD within 120 days from today; today when left out. show_dates lists the days with showtimes.  |
| `area_id` | string |  | Optional: a business area, given together with its district_id; the areas sit inside each district; pass the ID of an area inside an entry of districts from cinema_filters, or from movie_cinema_filters when listing…  |
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |
| `brand_id` | string |  | Optional: a cinema brand; pass the ID of an entry in brands from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `movie_id` | string | yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or…  |
| `format_id` | string |  | Optional: a screening format such as 3D; pass the ID of an entry in formats from movie_cinema_filters. Only matching cinemas are returned.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |
| `service_id` | string |  | Optional: a cinema service such as refunds or exchanges; pass the ID of an entry in services from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `district_id` | string |  | Optional: a district; pass the ID of an entry in districts from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `language_id` | string |  | Optional: a language version; pass the ID of an entry in languages from movie_cinema_filters. Only matching cinemas are returned.  |
| `hall_type_id` | string |  | Optional: a special hall such as IMAX; pass the ID of an entry in hall_types from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `subway_line_id` | string |  | Optional: a subway line; pass the ID of an entry in subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `subway_station_id` | string |  | Optional: a subway station, given together with its subway_line_id; pass the ID of a station inside an entry of subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only…  |

## Details

Returns cinema listings, upcoming showtimes, minimum ticket costs, and venue coordinates for a film in a designated city. Requests require a film identifier or URL along with a city identifier, with optional date and location filters. Results include up to 100 cinemas per page in a fixed order.

### Use cases

- Find local theaters screening a specific release on a chosen date.
- Locate venues offering specialized viewing formats like IMAX or 3D for a title.
- Map available cinema locations and upcoming screening times within a city.
- Compare minimum admission costs across different theaters showing the same film.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/movie-cinemas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"movie_id": "1474442", "city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `movie_id` | string | Yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or https://www.maoyan.com/films/1552906. Other forms are rejected before any charge. |
| `city_id` | string | Yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu. |
| `area_id` | string | No | Optional: a business area, given together with its district_id; the areas sit inside each district; pass the ID of an area inside an entry of districts from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `brand_id` | string | No | Optional: a cinema brand; pass the ID of an entry in brands from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `date` | string | No | The day, a Beijing-time date YYYY-MM-DD within 120 days from today; today when left out. show_dates lists the days with showtimes. |
| `district_id` | string | No | Optional: a district; pass the ID of an entry in districts from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `format_id` | string | No | Optional: a screening format such as 3D; pass the ID of an entry in formats from movie_cinema_filters. Only matching cinemas are returned. |
| `hall_type_id` | string | No | Optional: a special hall such as IMAX; pass the ID of an entry in hall_types from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `language_id` | string | No | Optional: a language version; pass the ID of an entry in languages from movie_cinema_filters. Only matching cinemas are returned. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold 100 cinemas. |
| `service_id` | string | No | Optional: a cinema service such as refunds or exchanges; pass the ID of an entry in services from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `subway_line_id` | string | No | Optional: a subway line; pass the ID of an entry in subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `subway_station_id` | string | No | Optional: a subway station, given together with its subway_line_id; pass the ID of a station inside an entry of subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "movie_cinemas",
  "count": 100,
  "next_page_token": "pt1.un8m4tNrnzKmS2o1s8obyxqDw49-q-iqX-wUtp5TkpFWVxRMztmNGPUKjz7-I75h0zfMen5pPVeD6_A8z7sTlFJQWktDuI9RqONH4QVSQfp26D6_Q-rS-0s_2v0Rsk9UUGqTqG9P567iyuFTTbtC_QMvy...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "maoyan",
  "results": [
    {
      "address": "西城区煤市街廊房头条交叉口东北角北京坊东区B1-B2层",
      "city_id": "1",
      "city_name": "北京",
      "collected_at": "2026-12-27T08:41:20+00:00",
      "currency": "CNY",
      "date": "2026-12-27",
      "id": "17023",
      "latitude": 39.9,
      "longitude": 116.4,
      "meituan_poi_id": "150609037",
      "movie_id": "1474442",
      "name": "保利国际影城（北京天安门CINITY店）",
      "platform": "maoyan",
      "price_min": 35,
      "promotion_labels": [
        "开卡特惠，首单1张票最高立减7.1元"
      ],
      "rank": 1,
      "show_times": [
        "16:50"
      ],
      "show_times_label": "近期场次: 16:50 | 17:20 | 17:50",
      "tags": [
        "退"
      ],
      "total_count": 279,
      "url": "https://m.maoyan.com/shows/17023"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique cinema identifier. |
| `results[].name` | Name of the cinema. |
| `results[].address` | Street address of the cinema venue. |
| `results[].price_min` | Lowest admission rate for this film at the venue on the selected date in Chinese yuan. |
| `results[].show_times[]` | Upcoming screening start times formatted in Beijing time (HH:MM). |
| `results[].tags[]` | Service features available at the cinema, such as ticket refunds, exchanges, or concessions. |
| `results[].meituan_poi_id` | Meituan point-of-interest identifier for the cinema location. |
| `next_page_token` | Pagination token required to retrieve the subsequent page of cinema results. |

### Notes

- `movie_id` accepts a Maoyan film identifier or a valid Maoyan movie URL, while `city_id` takes a numerical city ID.
- `date` defaults to today in Beijing time and accepts dates up to 120 days in advance.
- Results contain up to 100 cinemas per page; pass `next_page_token` to `page_token` to view the next page.
- If no cinemas are screening the movie on the selected date, the result list returns empty.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/movie-cinemas.json`](../../../catalog/models/maoyan/movie-cinemas.json) · Store page: https://www.sandbase.ai/model/maoyan/movie-cinemas
