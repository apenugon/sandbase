# Weibo Trending Search Details API: pricing, parameters and code examples

`weibo/trending-detail` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Ftrending-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up lifecycle metrics, ranking records, and duration for a specific Weibo trending topic using its exact search keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftrending-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftrending-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/trending-detail", "keyword": "圣诞节"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/trending-detail', {'keyword': '圣诞节'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/trending-detail", {
  "keyword": "圣诞节"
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
	result, err := c.Run(ctx, "weibo/trending-detail", sandbase.Params{
		"keyword": "圣诞节",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/trending-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | The trending search exactly as it reads on the list, with or without #. The title of a trending row works as it is. A search that has not been on the main list in the last 30 days, or was only on a category board,…  |

## Details

This endpoint returns lifecycle data and ranking metrics for a specific trending search topic on Weibo. It requires an exact matching keyword that appeared on the main trending board within the last 30 days. Returned details include peak rank, listing and delisting timestamps, active status, and historical data points.

### Use cases

- Track how long a promotional keyword stayed on the Weibo trending board.
- Monitor the peak ranking position achieved by a public relations topic.
- Analyze the lifecycle and drop-off timestamps of breaking news topics.
- Verify whether a brand hashtag actively appears on the main trending list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/trending-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "圣诞节"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The trending search exactly as it reads on the list, with or without #. The title of a trending row works as it is. A search that has not been on the main list in the last 30 days, or was only on a category board, returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_detail",
  "platform": "weibo",
  "results": {
    "best_rank": 13,
    "delisted_at": "2026-12-25T02:50:00+00:00",
    "duration_minutes": 65,
    "history": [],
    "is_listed": false,
    "listed_at": "2026-12-25T01:46:00+00:00",
    "platform": "weibo",
    "query": "圣诞节",
    "title": "圣诞节",
    "url": "https://s.weibo.com/weibo?q=%E5%9C%A3%E8%AF%9E%E8%8A%82"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The operation performed by the endpoint. |
| `platform` | The platform source for the trending data. |
| `results.best_rank` | The highest ranking position the search term achieved on the main list. |
| `results.delisted_at` | The timestamp when the search term left the trending list. |
| `results.duration_minutes` | The total number of minutes the topic remained on the trending board. |
| `results.is_listed` | Whether the search term is currently present on the trending list. |
| `results.listed_at` | The timestamp when the topic first entered the trending list. |
| `results.url` | The search URL corresponding to the trending term on Weibo. |

### Notes

- The keyword must match the trending entry title exactly, with or without leading and trailing hash symbols.
- Requests return empty results if the search term appeared only on category boards or has not been on the main list in the last 30 days.
- The history array provides up to 24 chronological points near the entry time and is empty for older records.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/trending-detail.json`](../../../catalog/models/weibo/trending-detail.json) · Store page: https://www.sandbase.ai/model/weibo/trending-detail
