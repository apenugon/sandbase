# Bilibili Creator Video Performance API: pricing, parameters and code examples

`bilibili/huahuo/upper-draft-performance` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-draft-performance#inspect)

**Price:** $0.006 per call · **Modes:** sync

Get content breakdown and audience traffic metrics for a Bilibili creator across a specified time window using their account ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-draft-performance#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-draft-performance#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-draft-performance", "upper_mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-draft-performance', {'upper_mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-draft-performance", {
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-draft-performance", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-draft-performance` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `day_range` | integer |  | Day range.  |
| `upper_mid` | integer | yes | Upper mid.  |

## Details

This endpoint returns aggregated content and viewership statistics for a specific Bilibili creator. It provides breakdowns of video duration, topic categories, traffic sources, and performance rankings relative to peers. Queries require the creator's member ID and optionally take a time window setting.

### Use cases

- Analyze a creator's preferred video duration profile across recent uploads.
- Inspect the category distribution to identify the primary content genres of a creator.
- Measure viewership device shares across mobile applications, desktop web, and TV platforms.
- Benchmark a creator's trending video frequency against peer accounts in the same niche.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-draft-performance" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |
| `day_range` | integer | No | Day range. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "draft_cnt": 18,
  "draft_percentile_tag": "",
  "duration_distribution": [
    {
      "count": 58.0,
      "section_desc": "1-3min"
    }
  ],
  "hot_draft_cnt": 18,
  "hot_percentile_tag": "高于75%同类UP主",
  "must_week_cnt": 2,
  "must_week_percentile_tag": "高于75%同类UP主",
  "order_cnt": 2,
  "order_percentile_tag": "",
  "partition_distribution": [
    {
      "count": 74.0,
      "section_desc": "影视"
    }
  ],
  "rank_cnt": 16,
  "rank_percentile_tag": "高于75%同类UP主",
  "traffic_distribution": [
    {
      "count": 0.791791995648753,
      "section_desc": "APP"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `draft_cnt` | Total number of videos included in the reporting period. |
| `duration_distribution[].section_desc` | Video duration range label, such as 1-3min or 3-5min. |
| `duration_distribution[].count` | Percentage share of videos that fall within the duration interval. |
| `hot_draft_cnt` | Count of trending or high-performing videos achieved in the period. |
| `hot_percentile_tag` | Comparative ranking label scoring the creator against peer accounts. |
| `partition_distribution[].section_desc` | Content category or partition name assigned to the videos. |
| `partition_distribution[].count` | Percentage share of uploads belonging to the content partition. |
| `traffic_distribution[].section_desc` | Traffic channel or device platform name, such as APP, PC, or OTT. |
| `traffic_distribution[].count` | Proportion of total views originating from the designated traffic channel. |

### Notes

- The `upper_mid` parameter requires the target creator's numerical user identifier.
- The `day_range` parameter accepts 1 for 30 days, 2 for 90 days, or 3 for 180 days, with 3 applied as the default.
- Percentile benchmark fields return empty strings when comparative peer data is unavailable.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-draft-performance.json`](../../../../catalog/models/bilibili/huahuo/upper-draft-performance.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-draft-performance
