# Taobao Trending Search Keywords API: pricing, parameters and code examples

`taobao/trending-searches` · data API · Taobao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/taobao.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=taobao%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List trending search queries from the Taobao home page search box, with an optional limit parameter to cap the number of returned results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=taobao%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=taobao%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taobao/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taobao/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("taobao/trending-searches", {});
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
	result, err := c.Run(ctx, "taobao/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/taobao/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the active trending search keywords displayed in the Taobao home page search box along with their relative rankings. Requests do not require inputs, but accept an optional limit parameter to restrict the result count. Responses contain up to ten items that rotate every ten minutes.

### Use cases

- Monitor rising product demand and consumer shopping interests on Taobao.
- Track keyword popularity shifts throughout the day.
- Identify trending product search terms to optimize e-commerce listings.
- Display live retail search queries in competitive analysis dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taobao/trending-searches" \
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
  "platform": "taobao",
  "results": [
    {
      "collected_at": "2026-12-27T14:56:05+00:00",
      "keyword": "高跟鞋",
      "platform": "taobao",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed operation. |
| `count` | Total number of search terms returned in the response. |
| `platform` | Target platform identifier. |
| `results[]` | List of trending search keyword entries. |
| `results[].collected_at` | Timestamp when the keyword was retrieved, in ISO 8601 format. |
| `results[].keyword` | Search term text displayed in the search box. |
| `results[].platform` | Platform name associated with the search result. |
| `results[].rank` | Ordinal rank position of the search term in the trending list. |

### Notes

- Pagination is not supported; results return in a single response.
- The optional limit parameter accepts an integer greater than or equal to 1 to truncate the returned list.
- The platform rotates the list periodically, serving the same dataset for approximately ten minutes.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/taobao/trending-searches.json`](../../../catalog/models/taobao/trending-searches.json) · Store page: https://www.sandbase.ai/model/taobao/trending-searches
