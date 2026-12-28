# Maoyan Daily Movie Box Office API: pricing, parameters and code examples

`maoyan/movie-box-office` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fmovie-box-office#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get daily mainland China box office revenue and performance figures for a movie using its Maoyan ID or web link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmovie-box-office#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fmovie-box-office#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/movie-box-office", "movie_id": "1552906"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/movie-box-office', {'movie_id': '1552906'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/movie-box-office", {
  "movie_id": "1552906"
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
	result, err := c.Run(ctx, "maoyan/movie-box-office", sandbase.Params{
		"movie_id": "1552906",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/maoyan/movie-box-office` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `end_date` | string |  | Last day, a Beijing-time date YYYY-MM-DD from a year ago to today and not before start_date; leave it out to end today.  |
| `movie_id` | string | yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |
| `start_date` | string |  | First day, a Beijing-time date YYYY-MM-DD from a year ago to today; leave it out to start from the release day, at most a year back.  |

## Details

This endpoint returns chronological day-by-day box office earnings for a single film in mainland China. It provides total gross in Chinese Yuan, display labels, daily ranks, and release day markers. Requests require a Maoyan film identifier or URL, with optional start and end dates.

### Use cases

- Track daily theatrical gross revenue curves across a film's theatrical run.
- Analyze opening-day and holiday box office performance for industry research.
- Compare daily revenue trajectory between competing theatrical releases.
- Feed verified daily cinema earnings into media analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/movie-box-office" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"movie_id": "1552906"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `movie_id` | string | Yes | A Maoyan film ID (the id on now_showing, search and other film rows, such as 1552906) or a film link such as https://m.maoyan.com/movie/1552906, https://m.maoyan.com/asgard/movie/1552906 or https://www.maoyan.com/films/1552906. Other forms are rejected before any charge. |
| `end_date` | string | No | Last day, a Beijing-time date YYYY-MM-DD from a year ago to today and not before start_date; leave it out to end today. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold up to 30 days. |
| `start_date` | string | No | First day, a Beijing-time date YYYY-MM-DD from a year ago to today; leave it out to start from the release day, at most a year back. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "movie_box_office",
  "count": 30,
  "next_page_token": "pt1.tvoAM-xUY8dNusIUKvcZp50bua3MoYFM2bn2_o9rJEzFcSmtqeODgF0HAR1rcgRT4Z3ZISt7tgofTkIwBe1ixa5ZpRoIHH2otnkTZ5bd9PIqKRphYGjhXdSM6ypUMEb90uhGLz4Z-jz9UCA1OWXj9QvnY...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "maoyan",
  "results": [
    {
      "box_office": 71152129,
      "box_office_label": "7115.2万",
      "collected_at": "2026-12-27T08:41:31+00:00",
      "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429589aea4b81e327392a78653c491a0764b.jpg?imageMogr2/quality/80",
      "currency": "CNY",
      "date": "2026-10-01",
      "day_status": "closed",
      "earliest_date": "2025-12-27",
      "end_date": "2026-12-27",
      "genres": [
        "犯罪"
      ],
      "is_release_day": true,
      "movie_id": "1552906",
      "platform": "maoyan",
      "rank": 1,
      "release_date": "2026-10-01",
      "start_date": "2026-10-01",
      "title": "神探之痕迹"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].date` | Calendar date of the box office record in YYYY-MM-DD format. |
| `results[].box_office` | Daily gross box office total measured in Chinese Yuan. |
| `results[].box_office_label` | Formatted box office revenue text string as presented on Maoyan. |
| `results[].day_status` | Completion state of the day, marked as closed for past dates or realtime for the current date. |
| `results[].is_release_day` | Boolean flag indicating whether the given date is the film's official premiere day. |
| `results[].rank` | Daily box office chart ranking for the movie. |
| `results[].title` | Official title of the film. |
| `next_page_token` | Pagination string to supply in page_token to fetch the subsequent page of results. |

### Notes

- The movie_id parameter accepts either a numeric identifier or a full Maoyan film URL.
- Dates use Beijing-time YYYY-MM-DD format and must fall between one year ago and today.
- Each page contains up to 30 records, skipping dates without recorded box office revenue.
- Queries for unreleased titles return an empty list.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/movie-box-office.json`](../../../catalog/models/maoyan/movie-box-office.json) · Store page: https://www.sandbase.ai/model/maoyan/movie-box-office
