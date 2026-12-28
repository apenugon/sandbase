# 1688 Trending Search Keywords API: pricing, parameters and code examples

`1688/trending-searches` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List current trending search terms and their ranks from the 1688 search box. Accepts an optional limit parameter to restrict the number of returned entries.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/trending-searches"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/trending-searches', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/trending-searches", {});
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
	result, err := c.Run(ctx, "1688/trending-searches", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |

## Details

This endpoint returns the active list of trending search terms and their rank positions from 1688. Requests do not require any input parameters to fetch the complete list. You can supply an optional limit parameter to shorten the number of entries returned.

### Use cases

- Track rising product queries on 1688 to spot wholesale inventory trends.
- Monitor keyword popularity shifts to optimize product listing titles.
- Benchmark wholesale demand against top search box suggestions.
- Feed live wholesale search trends into market research dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/trending-searches" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_searches",
  "count": 4,
  "platform": "alibaba1688",
  "results": [
    {
      "collected_at": "2026-12-27T14:45:21+00:00",
      "keyword": "九江羽绒服2026",
      "platform": "1688",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed search operation. |
| `count` | Total number of trending keyword items returned. |
| `platform` | Platform identifier for the query. |
| `results[]` | List of trending search keyword entries. |
| `results[].collected_at` | Timestamp recording when the keyword data was gathered. |
| `results[].keyword` | Search query phrase shown in the trending list. |
| `results[].platform` | Name of the marketplace platform for the keyword entry. |
| `results[].rank` | Numerical position of the keyword on the trending search list. |

### Notes

- The limit parameter accepts an integer of 1 or greater to restrict the number of rows returned.
- Omitting the limit parameter returns all available trending keywords in a single response.
- Rank values begin at 1 for the highest trending search term.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/trending-searches.json`](../../../catalog/models/1688/trending-searches.json) · Store page: https://www.sandbase.ai/model/1688/trending-searches
