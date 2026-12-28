# Maoyan Movies Now Showing API: pricing, parameters and code examples

`maoyan/now-showing` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fnow-showing#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List movies currently screening, on presale, or in preview screenings in a given city using its Maoyan city identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fnow-showing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=maoyan%2Fnow-showing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "maoyan/now-showing", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/now-showing', {'city_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("maoyan/now-showing", {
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
	result, err := c.Run(ctx, "maoyan/now-showing", sandbase.Params{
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

Same call via the path form: `POST /v1/api/maoyan/now-showing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |

## Details

This endpoint returns the complete list of movies currently playing, on presale, or holding preview screenings in a designated city. Each entry includes local theatrical metrics such as daily show counts, cinema counts, ranks, cast members, and available screen formats. Requests require a valid numeric Maoyan city ID.

### Use cases

- Track daily cinema screening volumes and theater penetration for theatrical releases in specific Chinese cities.
- Monitor presale schedules and preview screening rollouts for upcoming movie titles.
- Display local theater schedules, available viewing formats, and release dates within regional event guides.
- Analyze audience anticipation by comparing wish counts against active city theatrical rankings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/now-showing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "now_showing",
  "count": 90,
  "platform": "maoyan",
  "results": [
    {
      "cast": [
        "小罗伯特·唐尼"
      ],
      "city_id": "1",
      "city_name": "北京",
      "collected_at": "2026-12-27T08:41:09+00:00",
      "cover_url": "https://p0.pipi.cn/mediaplus/friday_image_fe/e429581425c14d25ced8185c7ed8d10d6fc0a.jpeg?imageMogr2/quality/80",
      "id": "1474442",
      "is_preview_screening": false,
      "platform": "maoyan",
      "rank": 1,
      "release_date": "2026-12-16",
      "release_label": "12月16日 周三",
      "show_summary_label": "今天283家影院放映5299场",
      "status": "showing",
      "title": "复仇者联盟5",
      "today_cinema_count": 283,
      "today_show_count": 5299,
      "total_count": 90,
      "url": "https://m.maoyan.com/asgard/movie/1474442",
      "versions": [
        "2D"
      ],
      "wish_count": 1493853
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique Maoyan identifier for the movie. |
| `results[].title` | The title of the film. |
| `results[].rank` | The listing position of the movie on Maoyan starting from 1. |
| `results[].status` | The release status of the title, such as showing or presale. |
| `results[].today_cinema_count` | The number of cinemas in the city screening the film today. |
| `results[].today_show_count` | The total number of showtimes scheduled for the film across the city today. |
| `results[].wish_count` | The total number of users who marked an interest in seeing the film. |
| `results[].versions[]` | Screening formats available for the title, such as 2D or IMAX. |
| `results[].cast[]` | Names of the lead actors displayed in the listing. |

### Notes

- city_id must be a digit string matching a Maoyan city ID, such as 1 for Beijing, 10 for Shanghai, or 59 for Chengdu.
- Results return in a single call without pagination controls.
- Passing limit truncates the returned array to that maximum number of entries but does not alter response structure.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/now-showing.json`](../../../catalog/models/maoyan/now-showing.json) · Store page: https://www.sandbase.ai/model/maoyan/now-showing
