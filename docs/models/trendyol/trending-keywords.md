# Trendyol Trending Searches API: pricing, parameters and code examples

`trendyol/trending-keywords` · data API · Trendyol · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trendyol.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=trendyol%2Ftrending-keywords#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List current trending search terms on Trendyol in Turkey in ranked order, with an optional limit parameter.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Ftrending-keywords#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=trendyol%2Ftrending-keywords#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "trendyol/trending-keywords"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('trendyol/trending-keywords', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("trendyol/trending-keywords", {});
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
	result, err := c.Run(ctx, "trendyol/trending-keywords", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/trendyol/trending-keywords` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This API retrieves the top trending search queries on Trendyol in Turkey along with their rank and search page URLs. It accepts an optional limit parameter to cap the number of items returned. Calls require no mandatory inputs to view current trending terms.

### Use cases

- Track consumer search demand across Turkish e-commerce in real time.
- Identify rising brand and product queries to optimize paid search campaigns.
- Monitor competitor brand names appearing in top marketplace searches.
- Display popular marketplace searches within shopping analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/trendyol/trending-keywords" \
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
  "action": "trending_keywords",
  "count": 10,
  "platform": "trendyol",
  "results": [
    {
      "collected_at": "2026-12-27T08:46:08+00:00",
      "is_highlighted": true,
      "keyword": "tül perde",
      "platform": "trendyol",
      "rank": 1,
      "url": "https://www.trendyol.com/sr?q=t%C3%BCl%20perde"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of trending search terms returned in the response. |
| `results[].keyword` | The trending search query phrase. |
| `results[].rank` | Numerical rank of the trending keyword, starting at 1. |
| `results[].is_highlighted` | Indicates whether the search query is visually highlighted on Trendyol. |
| `results[].url` | Direct link to the Trendyol search results page for the keyword. |
| `results[].collected_at` | Timestamp recording when the keyword rank was captured in ISO 8601 format. |

### Notes

- Requests do not require any input parameters to return the standard list of trending searches.
- The limit parameter accepts an integer of 1 or greater to restrict the number of returned entries.
- Results return approximately 10 keywords ordered from highest rank (1) downward.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/trendyol/trending-keywords.json`](../../../catalog/models/trendyol/trending-keywords.json) · Store page: https://www.sandbase.ai/model/trendyol/trending-keywords
