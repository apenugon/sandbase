# JD.com Trending Searches API: pricing, parameters and code examples

`jd/hot-search-words` · data API · JD.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/jd-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=jd%2Fhot-search-words#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Get real-time trending search keywords on JD.com, either platform-wide or filtered by a specific seed term.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fhot-search-words#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=jd%2Fhot-search-words#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/hot-search-words"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jd/hot-search-words', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("jd/hot-search-words", {});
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
	result, err := c.Run(ctx, "jd/hot-search-words", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/jd/hot-search-words` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Optional: leave it out for JD.com's current trending searches, or pass a word (up to 80 characters) for the trending searches related to it.  |

## Details

This endpoint returns current trending search queries ranked by JD.com. You can call it without parameters to inspect platform-wide hot searches, or provide a keyword to inspect related trending terms. The response supplies the search phrases and their ranking positions without search volume numbers.

### Use cases

- Track top-ranked e-commerce search terms across JD.com in real time.
- Discover related trending queries for a target product category keyword.
- Identify seasonal shopping spikes and rising product interests.
- Generate search suggestion lists based on platform-ranked consumer queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jd/hot-search-words" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Optional: leave it out for JD.com's current trending searches, or pass a word (up to 80 characters) for the trending searches related to it. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hot_search_words",
  "count": 14,
  "platform": "jd",
  "results": [
    {
      "collected_at": "2026-12-27T14:53:22+00:00",
      "keyword": "洗碗机",
      "platform": "jd",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of query action executed by the endpoint. |
| `count` | The total number of trending search keywords returned in the response. |
| `platform` | The platform identifier for the search data. |
| `results[]` | The list of trending search keyword records. |
| `results[].collected_at` | The UTC timestamp when the trending search entry was recorded. |
| `results[].keyword` | The trending search query text. |
| `results[].platform` | The platform identifier associated with the individual search entry. |
| `results[].rank` | The numeric ranking position of the trending search term, starting from 1. |

### Notes

- Pass an optional keyword of up to 80 characters to inspect related trending terms, or omit it to retrieve default platform-wide trends.
- The endpoint does not support pagination and typically returns around 14 keywords.
- Use the limit parameter to restrict the maximum number of items returned in the results list.
- Search volume figures are not provided by this endpoint.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jd/hot-search-words.json`](../../../catalog/models/jd/hot-search-words.json) · Store page: https://www.sandbase.ai/model/jd/hot-search-words
