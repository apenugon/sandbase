# Xianyu Trending Searches API: pricing, parameters and code examples

`xianyu/trending-searches` · data API · Xianyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xianyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xianyu%2Ftrending-searches#inspect)

**Price:** $0.001209 per run in this example (actual price may vary) · **Modes:** sync

List current rotating suggested search keywords from the Xianyu search box alongside their rank order using an optional limit parameter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xianyu%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xianyu/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xianyu/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xianyu/trending-searches", {});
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
	result, err := c.Run(ctx, "xianyu/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xianyu/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the active search keywords rotating in the Xianyu search box ordered by rank. It accepts an optional limit parameter to restrict the count of returned entries. No query string or search keyword input is required.

### Use cases

- Track shifts in secondhand market consumer demand across different times of day.
- Identify trending product categories to optimize listing titles for better visibility.
- Monitor seasonal product demand patterns directly from marketplace query suggestions.
- Collect real-time search suggestions to guide inventory acquisition strategies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xianyu/trending-searches" \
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
  "action": "trending_searches",
  "count": 10,
  "platform": "xianyu",
  "results": [
    {
      "collected_at": "2026-12-27T15:00:28+00:00",
      "keyword": "热水袋",
      "platform": "xianyu",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed API action. |
| `count` | Total number of search terms returned in the results array. |
| `platform` | Target marketplace platform name. |
| `results[]` | Array containing the current trending search keywords. |
| `results[].collected_at` | Timestamp recorded when the trending keyword was captured. |
| `results[].keyword` | Text of the suggested search query displayed on the platform. |
| `results[].platform` | Platform identifier associated with the result item. |
| `results[].rank` | Current position of the keyword in the suggested search list, starting from 1. |

### Notes

- The limit parameter accepts a positive integer (≥1) to cap the maximum number of items returned.
- This endpoint does not offer pagination parameters or subsequent page navigation.
- Search volume metrics are not included in the response.

### Pricing

$0.001209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xianyu/trending-searches.json`](../../../catalog/models/xianyu/trending-searches.json) · Store page: https://www.sandbase.ai/model/xianyu/trending-searches
