# 1688 Available Factory Rankings API: pricing, parameters and code examples

`1688/ranked-factories-categories` · data API · 1688 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/1688.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=1688%2Franked-factories-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List available factory leaderboard rankings on 1688 for a specified leaf category or retrieve platform-recommended rankings when no category is supplied.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=1688%2Franked-factories-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=1688%2Franked-factories-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "1688/ranked-factories-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('1688/ranked-factories-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("1688/ranked-factories-categories", {});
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
	result, err := c.Run(ctx, "1688/ranked-factories-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/1688/ranked-factories-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one…  |
| `category_id` | string |  | A leaf category ID; with it you get the rankings related to that category, without it the ones the platform recommends.  |

## Details

This API returns existing 1688 factory rankings, detailing category associations, rank types, and ranking titles. Pass an optional leaf category ID to inspect leaderboards specific to that niche, or omit it to view platform-suggested rankings. An optional limit parameter restricts the total number of returned rows.

### Use cases

- Discovering supported factory leaderboard types such as popularity, strength, or service for a specific category.
- Mapping category and ranking identifiers prior to querying specific ranked supplier lists.
- Populating supplier leaderboard navigation options inside procurement tools.
- Tracking recommended factory categories and spotlighted industries across 1688.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/1688/ranked-factories-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | string | No | A leaf category ID; with it you get the rankings related to that category, without it the ones the platform recommends. |
| `limit` | integer | No | Positive integer (1 or more): the most rows to return. Leave it out to get every row of the list; it only shortens the result and does not change the charge. Used on the category, word and filter lists that come in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ranked_factories_categories",
  "count": 28,
  "platform": "alibaba1688",
  "results": [
    {
      "category_id": "201356611",
      "category_name": "盘",
      "collected_at": "2026-12-27T14:45:35+00:00",
      "platform": "1688",
      "rank": 1,
      "rank_type": "popularity",
      "rank_type_label": "热度榜",
      "ranking_brief": "10万买家定制",
      "ranking_name": "盘热度榜"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of ranking entries returned. |
| `results[].category_id` | The unique identifier of the category linked to the ranking. |
| `results[].category_name` | The localized name of the category. |
| `results[].rank` | The display sequence number of the ranking list. |
| `results[].rank_type` | The classification code for the ranking, such as popularity, strength, or service. |
| `results[].rank_type_label` | The localized label for the ranking classification. |
| `results[].ranking_brief` | A short descriptive tagline summarizing the qualification or focus of the ranking. |
| `results[].ranking_name` | The full title of the factory ranking list. |

### Notes

- Supplying a leaf category_id filters results to rankings tied to that category; omitting it returns platform recommendations.
- The limit parameter accepts an integer of 1 or greater to restrict the number of rows returned.
- Leaving out the limit parameter returns the complete list of available rankings for the query.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/1688/ranked-factories-categories.json`](../../../catalog/models/1688/ranked-factories-categories.json) · Store page: https://www.sandbase.ai/model/1688/ranked-factories-categories
