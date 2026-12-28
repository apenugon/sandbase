# TapTap Top Game Charts API: pricing, parameters and code examples

`taptap/top-chart` · data API · TapTap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/taptap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=taptap%2Ftop-chart#inspect)

**Price:** $0.012063 per run in this example (actual price may vary) · **Modes:** sync

List top-ranking games from TapTap charts based on hot downloads, pre-registrations, player count, or new releases.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=taptap%2Ftop-chart#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=taptap%2Ftop-chart#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taptap/top-chart"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taptap/top-chart', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("taptap/top-chart", {});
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
	result, err := c.Run(ctx, "taptap/top-chart", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/taptap/top-chart` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `list_type` | string |  | Which chart: hot (default), reserve (most reserved), popular (most played) or new.  |

## Details

This endpoint returns ranking data for games listed on TapTap leaderboards. It outputs details such as ratings, review counts, follower totals, supported platforms, and descriptive tags. Requests accept a chart category selection and an optional limit on returned records.

### Use cases

- Track trending mobile games on the TapTap platform over time.
- Identify upcoming mobile titles with high pre-registration counts.
- Analyze popular tags and genres across top-ranked games.
- Benchmark review counts and average ratings against competitive mobile titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taptap/top-chart" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `list_type` | string | No | Which chart: hot (default), reserve (most reserved), popular (most played) or new. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "top_chart",
  "count": 10,
  "platform": "taptap",
  "results": [
    {
      "app_id": "43639",
      "description": "Minecraft官方正版沙盒游戏",
      "follower_count": 42316374,
      "icon_url": "https://img-tc.tapimg.com/market/images/99b92c0cc2ee806f61e00dc7feaa3a97.png/_tap_appicon.jpg",
      "platform": "taptap",
      "rank": 1,
      "rating": 6.7,
      "rating_scale": 10,
      "review_count": 131611,
      "supported_platforms": [
        "android"
      ],
      "tags": [
        "沙盒"
      ],
      "title": "我的世界：移动版",
      "url": "https://www.taptap.cn/app/43639"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | The position of the game on the selected chart. |
| `results[].title` | The official name of the game. |
| `results[].app_id` | The unique identifier for the game on TapTap. |
| `results[].rating` | The average user score for the game. |
| `results[].review_count` | The total number of reviews submitted by users. |
| `results[].follower_count` | The number of users following the game page. |
| `results[].supported_platforms[]` | An operating system or device platform supported by the title. |
| `results[].tags[]` | A genre or categorization tag assigned to the title. |

### Notes

- The list_type parameter accepts hot, reserve, popular, or new, defaulting to hot if not provided.
- The limit parameter restricts the output to at most the specified number of entries but does not paginate beyond the top entries.
- Charts return up to 10 entries per query.

### Pricing

$0.012063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/taptap/top-chart.json`](../../../catalog/models/taptap/top-chart.json) · Store page: https://www.sandbase.ai/model/taptap/top-chart
