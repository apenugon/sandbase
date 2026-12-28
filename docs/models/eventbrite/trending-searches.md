# Eventbrite City Trending Searches API: pricing, parameters and code examples

`eventbrite/trending-searches` · data API · Eventbrite · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/eventbrite.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=eventbrite%2Ftrending-searches#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List popular search queries and ranking scores for a specific city on Eventbrite using a localized city slug.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ftrending-searches#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=eventbrite%2Ftrending-searches#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eventbrite/trending-searches", "city": "ny--new-york"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eventbrite/trending-searches', {'city': 'ny--new-york'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("eventbrite/trending-searches", {
  "city": "ny--new-york"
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
	result, err := c.Run(ctx, "eventbrite/trending-searches", sandbase.Params{
		"city": "ny--new-york",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/eventbrite/trending-searches` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string | yes | The city as Eventbrite writes it, such as ny--new-york or united-kingdom--london.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves trending event search terms for a designated city along with Eventbrite search scores and ranks. It requires a formatted city slug, such as 'ny--new-york', and accepts an optional limit parameter to restrict the count of returned terms.

### Use cases

- Identify high-demand local entertainment and party themes to plan upcoming events.
- Track shifting consumer interest in local activities across major metropolitan areas.
- Optimize keyword targeting for event marketing campaigns based on current city search volume.
- Populate local event discovery interfaces with autocomplete suggestions based on top searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eventbrite/trending-searches" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "ny--new-york"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | Yes | The city as Eventbrite writes it, such as ny--new-york or united-kingdom--london. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending_searches",
  "count": 12,
  "platform": "eventbrite",
  "results": [
    {
      "city": "ny--new-york",
      "platform": "eventbrite",
      "query": "new years eve parties",
      "rank": 1,
      "score": 6836,
      "url": "https://www.eventbrite.com/d/ny--new-york/new-years-eve-parties/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of operation performed by the endpoint. |
| `count` | The total number of search terms returned in the response. |
| `results[].city` | The city identifier associated with the search query. |
| `results[].query` | The text of the trending search query. |
| `results[].rank` | The numerical position of the search term based on popularity. |
| `results[].score` | The platform search score assigned to the query. |
| `results[].url` | The web address for the search term results page on Eventbrite. |

### Notes

- The city parameter requires Eventbrite-specific slug formatting, such as 'ny--new-york' or 'united-kingdom--london'.
- The limit parameter trims the maximum number of results returned down from the default total of approximately 12 items.
- The endpoint orders query ranks starting at 1 for the most popular term.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eventbrite/trending-searches.json`](../../../catalog/models/eventbrite/trending-searches.json) · Store page: https://www.sandbase.ai/model/eventbrite/trending-searches
