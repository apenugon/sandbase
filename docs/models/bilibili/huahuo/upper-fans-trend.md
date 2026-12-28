# Bilibili Creator Follower Trends API: pricing, parameters and code examples

`bilibili/huahuo/upper-fans-trend` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-fans-trend#inspect)

**Price:** $0.006 per call · **Modes:** sync

Get daily follower metrics and historical growth rates for a specified Bilibili creator account over multiple time windows.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-fans-trend#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-fans-trend#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-fans-trend", "upper_mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-fans-trend', {'upper_mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-fans-trend", {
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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-fans-trend", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-fans-trend` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upper_mid` | integer | yes | Upper mid.  |
| `query_type` | integer |  | Query type.  |

## Details

This endpoint returns daily follower statistics alongside net gain numbers and percentage growth rates over 7, 30, 90, 180, and 365 days. Users supply a creator UID to view historical momentum and audience trajectory. An optional query type parameter toggles between total follower counts and daily growth numbers.

### Use cases

- Analyze long-term audience growth patterns for specific Bilibili content channels.
- Assess short-term versus annual follower momentum before establishing creator partnerships.
- Track daily follower fluctuations to evaluate the performance of recent video releases.
- Benchmark channel expansion rates across 30-day and 90-day intervals against competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-fans-trend" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |
| `query_type` | integer | No | Query type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data_statistics_by_day_vos": [
    {
      "count": 94,
      "date": "2025-12-25"
    }
  ],
  "fans_inc180": 784517,
  "fans_inc30": 47443,
  "fans_inc365": 1127955,
  "fans_inc7": 7449,
  "fans_inc90": 222000,
  "fans_inc_rate180": 228.37,
  "fans_inc_rate30": 4.39,
  "fans_inc_rate365": 1199952.13,
  "fans_inc_rate7": 0.66,
  "fans_inc_rate90": 24.5
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data_statistics_by_day_vos[]` | List of daily follower data points for the account. |
| `data_statistics_by_day_vos[].count` | Total follower count or daily follower increment for the specified date. |
| `data_statistics_by_day_vos[].date` | Date of the metric entry in YYYY-MM-DD format. |
| `fans_inc7` | Net follower change over the last 7 days. |
| `fans_inc30` | Net follower change over the last 30 days. |
| `fans_inc365` | Net follower change over the last 365 days. |
| `fans_inc_rate7` | Follower growth percentage rate over the last 7 days. |
| `fans_inc_rate30` | Follower growth percentage rate over the last 30 days. |
| `fans_inc_rate365` | Follower growth percentage rate over the last 365 days. |

### Notes

- The upper_mid parameter requires the creator numeric user ID (UID).
- The query_type parameter accepts 1 for total followers or 2 for daily follower growth, defaulting to 1.
- Growth rates and net counts are pre-calculated for standard intervals of 7, 30, 90, 180, and 365 days.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-fans-trend.json`](../../../../catalog/models/bilibili/huahuo/upper-fans-trend.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-fans-trend
