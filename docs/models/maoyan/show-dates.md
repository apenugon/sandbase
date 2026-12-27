# Maoyan Movie Showtime Dates API: pricing, parameters and code examples

`maoyan/show-dates` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fshow-dates#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List upcoming showtime dates for a specific film in a selected city using Maoyan movie and city identifiers.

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
  -d '{"model": "maoyan/show-dates", "movie_id": "1474442", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/show-dates', {'movie_id': '1474442', 'city_id': '1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("maoyan/show-dates", {
  "movie_id": "1474442",
  "city_id": "1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "maoyan/show-dates", sandbase.Params{
	"movie_id": "1474442",
	"city_id": "1",
})
```

Same call via the path form: `POST /v1/api/maoyan/show-dates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |
| `movie_id` | string | yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or…  |

## Details

This endpoint returns the calendar dates from today onward where a movie has scheduled screenings in a target city. It requires a Maoyan movie ID or movie URL alongside a valid city ID. Each entry includes the screening date in Beijing time, presale status, and city identifiers.

### Use cases

- Determine which upcoming calendar days have active screenings for a film in a specific metropolitan area.
- Check whether advance ticket presales are enabled for upcoming film release dates.
- Retrieve valid date values required to query cinema schedules and screening filters.
- Monitor the screening window duration and theatrical run of movies across different cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/show-dates" \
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
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "show_dates",
  "count": 9,
  "platform": "maoyan",
  "results": [
    {
      "city_id": "1",
      "city_name": "北京",
      "collected_at": "2026-12-27T08:41:17+00:00",
      "date": "2026-12-27",
      "is_presale": false,
      "movie_id": "1474442",
      "platform": "maoyan",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of showtime date records returned in the response. |
| `results[].city_id` | Maoyan city identifier corresponding to the query. |
| `results[].city_name` | Name of the city in Chinese. |
| `results[].collected_at` | UTC timestamp showing when the record was captured. |
| `results[].date` | Screening date formatted as YYYY-MM-DD in Beijing time. |
| `results[].is_presale` | Indicates whether tickets for this date are in advance presale status. |
| `results[].movie_id` | Maoyan movie identifier corresponding to the query. |
| `results[].rank` | Sequential order rank of the screening date. |

### Notes

- The movie_id parameter accepts either a numeric Maoyan film identifier or a standard Maoyan movie URL.
- Results return without pagination; all available dates appear in a single response unless constrained by the limit parameter.
- Queries for films with no active or presale showtimes in the specified city return an empty results list.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/show-dates.json`](../../../catalog/models/maoyan/show-dates.json) · Store page: https://www.sandbase.ai/model/maoyan/show-dates
