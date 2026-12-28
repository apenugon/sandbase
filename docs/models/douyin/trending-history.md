# Douyin Trending List History API: pricing, parameters and code examples

`douyin/trending-history` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Ftrending-history#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Retrieve historical trending topics, rankings, and popularity metrics from Douyin leaderboards over a specified lookback window.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Ftrending-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Ftrending-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/trending-history"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/trending-history', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/trending-history", {});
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
	result, err := c.Run(ctx, "douyin/trending-history", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/trending-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board` | string |  | Board to read: hotspot (default), entertainment, social or challenge.  |
| `hours` | integer |  | For trending_history: how many hours to look back, from 1 to 168 (default 24).  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns historical trending topics from Douyin along with their peak rankings and active timeframes. Callers can filter by specific board categories such as hotspot, entertainment, social, or challenge, and set a historical lookback window between 1 and 168 hours.

### Use cases

- Track the lifespan and peak ranking of viral topics on Douyin.
- Analyze topic popularity scores across entertainment and challenge boards.
- Monitor when news keywords enter and exit the trending lists.
- Review trending leaderboard shifts over historical windows of up to seven days.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/trending-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | Board to read: hotspot (default), entertainment, social or challenge. |
| `hours` | integer | No | For trending_history: how many hours to look back, from 1 to 168 (default 24). |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_history",
  "count": 160,
  "platform": "douyin",
  "results": [
    {
      "best_rank": 1,
      "board": "hotspot",
      "first_seen_at": "2026-12-26T15:01:35+00:00",
      "is_on_board": false,
      "keyword": "王楚钦2:1击败向鹏",
      "last_seen_at": "2026-12-27T04:09:28+00:00",
      "peak_hot_value": 12098406,
      "platform": "douyin",
      "snapshot_count": 104
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action type executed for the query. |
| `count` | The total number of trending topic records returned. |
| `results[].keyword` | The text or title of the trending topic. |
| `results[].board` | The board category where the topic was recorded. |
| `results[].best_rank` | The highest leaderboard position attained by the topic during the selected period. |
| `results[].first_seen_at` | The ISO 8601 timestamp when the topic was first observed on the board. |
| `results[].last_seen_at` | The ISO 8601 timestamp when the topic was last observed on the board. |
| `results[].is_on_board` | Indicates whether the topic is actively present on the board at the time of the query. |
| `results[].peak_hot_value` | The maximum hotness score reached by the topic. |
| `results[].snapshot_count` | The number of individual leaderboard snapshots where this topic appeared. |

### Notes

- The hours parameter accepts an integer between 1 and 168, defaulting to 24 hours.
- Allowed board values are hotspot, entertainment, social, and challenge.
- The limit parameter restricts the total number of items returned in the response array.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyin/trending-history.json`](../../../catalog/models/douyin/trending-history.json) · Store page: https://www.sandbase.ai/model/douyin/trending-history
