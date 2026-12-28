# Bangumi Daily Airing Schedule API: pricing, parameters and code examples

`bangumi/calendar` · data API · Bangumi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bangumi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bangumi%2Fcalendar#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the current season's anime broadcasting schedule across weekdays from Bangumi with an optional count limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bangumi%2Fcalendar#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bangumi%2Fcalendar#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bangumi/calendar"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bangumi/calendar', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bangumi/calendar", {});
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
	result, err := c.Run(ctx, "bangumi/calendar", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bangumi/calendar` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

Retrieves the weekly broadcast calendar for currently airing anime on Bangumi. Each entry includes the scheduled broadcast day, titles, user ratings, viewing metrics, and platform rankings. The request takes an optional limit parameter to cap the number of returned rows.

### Use cases

- Displaying daily anime release calendars on fan tracking portals.
- Monitoring viewer counts and rating trajectories for currently airing series.
- Sorting current season broadcasts by day of the week and schedule position.
- Populating media databases with canonical Bangumi subject URLs and poster covers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bangumi/calendar" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "calendar",
  "count": 114,
  "platform": "bangumi",
  "results": [
    {
      "collected_at": "2026-12-27T08:37:42+00:00",
      "cover_url": "https://lain.bgm.tv/pic/cover/l/1c/b4/390200_Z9jPp.jpg",
      "date": "2026-10-05",
      "doing_count": 6,
      "id": "390200",
      "original_title": "列女战纪：女娲石记",
      "platform": "bangumi",
      "rank": 1,
      "rating": 3.9,
      "rating_count": 10,
      "rating_scale": 10,
      "title": "列女战纪：女娲石记",
      "url": "https://bgm.tv/subject/390200",
      "weekday": 1,
      "weekday_label": "星期一"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of schedule entries returned in the response. |
| `results[].id` | Unique subject identifier on Bangumi. |
| `results[].title` | Localized or primary display title of the series. |
| `results[].original_title` | Original title of the anime series. |
| `results[].weekday` | Day of the week the anime broadcasts, where 1 corresponds to Monday and 7 to Sunday. |
| `results[].date` | Initial air date of the anime series. |
| `results[].doing_count` | Number of Bangumi users actively marking the series as watching. |
| `results[].rating` | Average user rating score on a 10-point scale. |
| `results[].site_rank` | Overall rank of the series across the entire platform, present only for ranked shows. |
| `results[].cover_url` | URL pointing to the cover image poster of the series. |

### Notes

- The limit parameter must be an integer greater than or equal to 1, and omitting it returns the full schedule.
- The site_rank field is omitted for titles that have not accrued enough ratings to qualify for a platform rank.
- Requests made after a period of inactivity may require up to 20 seconds to return data.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bangumi/calendar.json`](../../../catalog/models/bangumi/calendar.json) · Store page: https://www.sandbase.ai/model/bangumi/calendar
