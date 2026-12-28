# Bilibili Creator Video Metric Trends API: pricing, parameters and code examples

`bilibili/huahuo/upper-draft-trend` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-draft-trend#inspect)

**Price:** $0.006 per call · **Modes:** sync

Get metric trend statistics and video performance history for a specific Bilibili creator using their user ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-draft-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-draft-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-draft-trend", "upper_mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-draft-trend', {'upper_mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-draft-trend", {
  "upper_mid": 359844033
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-draft-trend", sandbase.Params{
		"upper_mid": 359844033,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-draft-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upper_mid` | integer | yes | Upper mid.  |
| `trend_type` | integer |  | Trend type.  |

## Details

This endpoint returns video performance trends—such as view counts, likes, comments, danmaku counts, or watch duration—for a designated Bilibili creator. It provides aggregate summary numbers including minimum, maximum, and median metrics alongside detailed records for individual videos. Requests require the creator numeric ID (`upper_mid`) and an optional metric category identifier (`trend_type`).

### Use cases

- Track view and engagement changes across an uploader's recent video releases.
- Evaluate whether a newly released video outperforms the creator's historical median metric.
- Assess audience interaction by checking trends in danmaku and comment volume over time.
- Benchmark individual video performance counts against creator-level minimum and maximum values.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-draft-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |
| `trend_type` | integer | No | Trend type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "max_cnt": 7351286,
  "median": 3123701.5,
  "min_cnt": 1027675,
  "upper_draft_trend_info_vos": [
    {
      "av_id": "117216754470608",
      "bv_id": "BV13Rty6pEeB",
      "cover": "http://i2.hdslb.com/bfs/archive/64acf77193875d8af5a4f7c7876cd9c0f560c31a.jpg",
      "history_rank": 0,
      "is_current_high_interact": 1,
      "is_history_explode": 1,
      "is_history_hot": 1,
      "is_spark_avid": 1,
      "play": 1827070,
      "pub_date": "2026-09-05 17:33:45",
      "title": "【4k超清】《乾乾特工·西部篇》牛仔回归……",
      "trend_cnt": 1827070
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `max_cnt` | The highest count recorded for the requested metric across the analyzed videos. |
| `median` | The median count for the requested metric across the analyzed videos. |
| `min_cnt` | The lowest count recorded for the requested metric across the analyzed videos. |
| `upper_draft_trend_info_vos[]` | List of individual video records included in the trend analysis. |
| `upper_draft_trend_info_vos[].bv_id` | The alphanumeric BV identifier for the video. |
| `upper_draft_trend_info_vos[].title` | The title of the video. |
| `upper_draft_trend_info_vos[].pub_date` | The timestamp indicating when the video became available. |
| `upper_draft_trend_info_vos[].play` | The total play count for the video. |
| `upper_draft_trend_info_vos[].trend_cnt` | The recorded count for the video matching the requested metric type. |
| `upper_draft_trend_info_vos[].is_history_hot` | Flag indicating whether the video historically qualified as a hot video. |

### Notes

- The upper_mid parameter requires the target Bilibili creator's numeric account ID.
- The trend_type parameter accepts integer values: 3 for views, 4 for likes, 5 for comments, 6 for danmaku comments, and 7 for watch time.
- If trend_type is omitted, the query defaults to views (type 3).

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-draft-trend.json`](../../../../catalog/models/bilibili/huahuo/upper-draft-trend.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-draft-trend
