# Weibo Today's Trending Searches API: pricing, parameters and code examples

`weibo/trending-today` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Ftrending-today#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List the top 50 search queries recorded on Weibo's daily trending page without requiring any input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftrending-today#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Ftrending-today#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/trending-today"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/trending-today', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/trending-today", {});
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
	result, err := c.Run(ctx, "weibo/trending-today", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/trending-today` with the body above minus `model`.

## Details

Retrieve the 50 search terms featured on Weibo's daily trending page, including items that have fallen off the live rankings. Each entry contains the daily rank, heat score, search URL, and timestamp. No request parameters are required.

### Use cases

- Track daily public discussion trends and viral events across Weibo.
- Archive popular search terms along with their daily heat scores for sentiment research.
- Monitor whether specific brand or entity keywords appeared on the daily list.
- Detect newly surfaced topics by checking timestamps and novelty flags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/trending-today" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_today",
  "count": 50,
  "platform": "weibo",
  "results": [
    {
      "hot_value": 3732287,
      "is_hot": false,
      "is_new": false,
      "listed_at": "2026-12-27T14:02:00+00:00",
      "platform": "weibo",
      "query": "纯稚 发卖",
      "rank": 1,
      "title": "纯稚 发卖",
      "url": "https://s.weibo.com/weibo?q=%E7%BA%AF%E7%A8%9A%20%E5%8F%91%E5%8D%96"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of search items returned in the response. |
| `results[].rank` | Numerical position of the search topic on the daily trending page. |
| `results[].title` | Headline title of the trending search topic. |
| `results[].query` | Exact search query string associated with the topic. |
| `results[].hot_value` | Heat score indicating the topic's search volume and activity level for the day. |
| `results[].listed_at` | ISO 8601 timestamp indicating when the search term entered the list. |
| `results[].is_hot` | Boolean flag indicating if the topic is marked with a hot badge. |
| `results[].is_new` | Boolean flag indicating if the topic recently entered the trending rankings. |
| `results[].url` | Direct link to the search results page for the query on Weibo. |

### Notes

- No request parameters are accepted; calling the endpoint returns a fixed batch of up to 50 results.
- Rank and heat scores reflect the daily aggregation page rather than the real-time trending list.
- Early in the morning, some results may show timestamps from the previous day until the daily list refreshes.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/trending-today.json`](../../../catalog/models/weibo/trending-today.json) · Store page: https://www.sandbase.ai/model/weibo/trending-today
