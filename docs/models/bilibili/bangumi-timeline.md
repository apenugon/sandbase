# Bilibili Anime Airing Schedule API: pricing, parameters and code examples

`bilibili/bangumi-timeline` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-timeline#inspect)

**Price:** $0.06 per run in this example (actual price may vary) · **Modes:** sync

List anime airing schedules across a 13-day window or for the current day using the optional day parameter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-timeline#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-timeline#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-timeline"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-timeline', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-timeline", {});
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
	result, err := c.Run(ctx, "bilibili/bangumi-timeline", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/bangumi-timeline` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `day` | string |  | all (default) covers 13 days, from 6 days ago to 6 days ahead; today keeps today only, in Beijing time.  |

## Details

This endpoint delivers airing timetables for anime series on Bilibili. It returns titles, episode identifiers, cover image links, and release timestamps spanning from six days prior to six days ahead. Requests accept an optional filter to isolate entries scheduled for the current day in Beijing time.

### Use cases

- Building a calendar dashboard to track upcoming anime episodes.
- Displaying daily anime timetables on an entertainment fan portal.
- Tracking delayed broadcasts across scheduled animated shows.
- Integrating episode metadata and poster art into media catalog systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-timeline" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `day` | string | No | all (default) covers 13 days, from 6 days ago to 6 days ahead; today keeps today only, in Beijing time. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_timeline",
  "count": 49,
  "platform": "bilibili",
  "results": [
    {
      "cover_url": "https://i0.hdslb.com/bfs/bangumi/image/f0efd52c98b3607f6fa2f74253b67897620e771d.jpg",
      "date": "12-22",
      "day_of_week": 2,
      "episode_id": "9028249",
      "episode_label": "第1话-第26话",
      "is_delayed": false,
      "is_published": true,
      "is_today": false,
      "platform": "bilibili",
      "posted_at": "2026-12-22T02:00:00+00:00",
      "season_id": "6180",
      "square_cover_url": "https://i0.hdslb.com/bfs/bangumi/image/ef32f5baac1e69e2056dc01ddb876fdb72cd2f98.jpg",
      "title": "变形金刚：领袖之证 第二季 中文配音",
      "url": "https://www.bilibili.com/bangumi/play/ss6180"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of scheduled anime releases returned in the response. |
| `results[].title` | Name of the anime series or season. |
| `results[].season_id` | Unique identifier for the anime season. |
| `results[].episode_label` | Display text indicating the episode number or range. |
| `results[].posted_at` | Scheduled broadcast timestamp formatted in ISO 8601. |
| `results[].day_of_week` | Numeric representation of the day of the week for the broadcast. |
| `results[].is_delayed` | Boolean flag indicating whether the scheduled episode release encountered a delay. |
| `results[].url` | Direct URL to view the anime season or episode on Bilibili. |

### Notes

- The day parameter accepts 'all' (default) for a 13-day window or 'today' for the current day.
- Date calculations and daily filtering operate in Beijing time (UTC+8).
- All matching broadcast items return in a single response array without pagination.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-timeline.json`](../../../catalog/models/bilibili/bangumi-timeline.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-timeline
