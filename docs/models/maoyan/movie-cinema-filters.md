# Maoyan Cinema Filters for a Film API: pricing, parameters and code examples

`maoyan/movie-cinema-filters` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-cinema-filters#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

Get available cinema search filters for a specific film in a selected city and date. It returns counts and identifiers for cinema brands, districts, subway lines, hall types, services, formats, and languages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/movie-cinema-filters", "movie_id": "1474442", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/movie-cinema-filters', {'movie_id': '1474442', 'city_id': '1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("maoyan/movie-cinema-filters", {
  "movie_id": "1474442",
  "city_id": "1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "maoyan/movie-cinema-filters", sandbase.Params{
	"movie_id": "1474442",
	"city_id": "1",
})
```

Same call via the path form: `POST /v1/api/maoyan/movie-cinema-filters` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | The day, a Beijing-time date YYYY-MM-DD within 120 days from today; today when left out. show_dates lists the days with showtimes.  |
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |
| `movie_id` | string | yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or…  |

## Details

This endpoint provides all available filtering criteria for cinemas screening a specific movie in a target city on a given date. It returns metadata for brands, administrative districts, subway stations, screening formats, hall types, and available services along with matched cinema counts. It requires a film ID or URL and a city ID, with an optional date parameter.

### Use cases

- Populate multi-category filter dropdowns in a movie ticket aggregation interface.
- Identify which city districts or subway lines have theaters screening a specific film.
- Check availability of premium auditorium types like IMAX or Dolby Atmos for a title.
- Extract valid brand, format, and service IDs to feed downstream cinema search endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/movie-cinema-filters" \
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
| `date` | string | No | The day, a Beijing-time date YYYY-MM-DD within 120 days from today; today when left out. show_dates lists the days with showtimes. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "movie_cinema_filters",
  "platform": "maoyan",
  "results": {
    "brands": [
      {
        "cinema_count": 18,
        "id": "188982",
        "name": "万达影城"
      }
    ],
    "cinema_count": 283,
    "city_id": "1",
    "city_name": "北京",
    "collected_at": "2026-12-27T08:41:19+00:00",
    "date": "2026-12-27",
    "districts": [
      {
        "areas": [
          {
            "cinema_count": 10,
            "id": "673",
            "name": "望京"
          }
        ],
        "cinema_count": 76,
        "id": "14",
        "name": "朝阳区"
      }
    ],
    "formats": [
      {
        "id": "4D",
        "name": "4D"
      }
    ],
    "hall_types": [
      {
        "id": "2",
        "name": "IMAX厅"
      }
    ],
    "languages": [
      {
        "id": "原版",
        "name": "原版"
      }
    ],
    "movie_id": "1474442",
    "platform": "maoyan",
    "services": [
      {
        "cinema_count": 273,
        "id": "3",
        "name": "可改签"
      }
    ],
    "subway_lines": [
      {
        "cinema_count": 33,
        "id": "342",
        "name": "1号线八通线",
        "stations": [
          {
            "cinema_count": 3,
            "id": "8204",
            "name": "国贸"
          }
        ]
      }
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.cinema_count` | Total count of cinemas screening the film in the specified city on the given date. |
| `results.brands[].id` | Unique identifier for the cinema brand. |
| `results.brands[].name` | Display name of the cinema brand. |
| `results.districts[].areas[].id` | Unique identifier for a commercial or neighborhood shopping area within a district. |
| `results.subway_lines[].stations[].name` | Name of the subway station near screening venues. |
| `results.hall_types[].name` | Auditorium technology or theater type, such as IMAX or CGS. |
| `results.formats[].id` | Screening visual format identifier, such as 2D, 3D, or 4D. |
| `results.languages[].id` | Audio language track identifier, such as original version or Mandarin. |
| `results.services[].name` | Customer service feature supported by the cinema, such as ticket refund or exchange. |

### Notes

- Accepts a numeric Maoyan film ID or full URLs matching mobile and desktop movie path formats.
- The date parameter accepts YYYY-MM-DD format up to 120 days ahead and defaults to the current day in Beijing time.
- When a film has no scheduled screenings for the chosen day and city, filter arrays are empty and cinema_count returns 0.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/movie-cinema-filters.json`](../../../catalog/models/maoyan/movie-cinema-filters.json) · Store page: https://www.sandbase.ai/model/maoyan/movie-cinema-filters
