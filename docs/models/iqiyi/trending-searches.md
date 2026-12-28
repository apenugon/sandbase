# iQIYI Trending Searches API: pricing, parameters and code examples

`iqiyi/trending-searches` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List current trending search queries on iQIYI along with their ranks and click counts. An optional limit parameter controls the maximum number of items returned.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/trending-searches", {});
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
	result, err := c.Run(ctx, "iqiyi/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the top real-time search queries on iQIYI, including rankings, search terms, click volumes, and target links. It accepts an optional limit parameter to cap the number of returned results. No mandatory parameters are required.

### Use cases

- Track popular Chinese entertainment content and trending video titles in real time.
- Analyze search volume patterns to understand consumer media consumption habits.
- Feed current search trends into entertainment content recommendation engines.
- Monitor keyword visibility and ranking positions for specific shows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/trending-searches" \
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
  "platform": "iqiyi",
  "results": [
    {
      "click_count": 1364,
      "id": "6291888097295101",
      "platform": "iqiyi",
      "query": "哈哈哈哈哈特别篇",
      "rank": 1,
      "url": "https://www.iqiyi.com/a_1phcwino1ox.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the action executed by the endpoint. |
| `count` | The total number of search results returned in the response. |
| `platform` | The platform identifier for the search data. |
| `results[]` | The list of trending search entries. |
| `results[].click_count` | The number of clicks associated with the search query. |
| `results[].id` | The unique identifier for the trending entry. |
| `results[].platform` | The platform name for the individual search result. |
| `results[].query` | The search query text. |
| `results[].rank` | The current numerical rank of the query on the trending list. |
| `results[].url` | The web destination link for the search query on iQIYI. |

### Notes

- The limit parameter accepts an integer greater than or equal to 1 to restrict the number of items returned.
- Passing a limit parameter only trims the results array and never retrieves additional records beyond the default list.
- Omitting the request body returns the full list of up to 20 trending search entries.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/trending-searches.json`](../../../catalog/models/iqiyi/trending-searches.json) · Store page: https://www.sandbase.ai/model/iqiyi/trending-searches
