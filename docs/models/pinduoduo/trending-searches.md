# Pinduoduo Trending Searches API: pricing, parameters and code examples

`pinduoduo/trending-searches` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List the trending search keywords displayed under the Pinduoduo search box along with their ranking and search box placeholder text.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/trending-searches", {});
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
	result, err := c.Run(ctx, "pinduoduo/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the public trending search terms displayed on Pinduoduo, ranked in platform order starting from 1. Each entry contains the trending keyword, rank position, collection timestamp, and the grey placeholder keyword from the search box. An optional limit parameter can restrict the number of results returned.

### Use cases

- Track shifts in consumer product interest on Pinduoduo in real time.
- Optimize store search optimization by targeting platform-wide trending keywords.
- Monitor competitor categories appearing in primary search suggestions.
- Feed trending e-commerce product queries into market research dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/trending-searches" \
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
  "count": 20,
  "platform": "pinduoduo",
  "results": [
    {
      "collected_at": "2026-12-27T08:31:46+00:00",
      "keyword": "耳机",
      "placeholder_keyword": "手机壳",
      "platform": "pinduoduo",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the action executed by the query. |
| `count` | The total count of search keyword entries returned in the response. |
| `platform` | The target platform name. |
| `results[]` | The list of trending search keyword records. |
| `results[].collected_at` | The ISO 8601 UTC timestamp recording when the trending term was observed. |
| `results[].keyword` | The trending search phrase displayed below the search box. |
| `results[].placeholder_keyword` | The grey placeholder text displayed inside the search input box. |
| `results[].rank` | The position of the trending word in the platform list, starting at 1. |

### Notes

- This endpoint does not support pagination.
- The limit parameter accepts an integer of 1 or greater to restrict the number of returned results.
- The platform displays roughly 20 uniform trending search terms to all visitors at any given time.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/trending-searches.json`](../../../catalog/models/pinduoduo/trending-searches.json) · Store page: https://www.sandbase.ai/model/pinduoduo/trending-searches
