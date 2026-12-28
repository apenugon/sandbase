# Pinterest Topic Details API: pricing, parameters and code examples

`pinterest/topic-info` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftopic-info#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Look up topic information from Pinterest, including follower counts, related boards, subtopics, and trending searches using a topic ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftopic-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftopic-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/topic-info", "topic_id": "918530398158"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/topic-info', {'topic_id': '918530398158'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/topic-info", {
  "topic_id": "918530398158"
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
	result, err := c.Run(ctx, "pinterest/topic-info", sandbase.Params{
		"topic_id": "918530398158",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/topic-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `topic_id` | string | yes | A numeric topic ID, or a topic page link https://www.pinterest.com/ideas/<name>/<ID>/. IDs come from topic_categories, the topic_ids of trend_reports, and the related topic lists in topic_info.  |

## Details

This endpoint returns metadata and associated content for a specific Pinterest topic. It outputs follower counts, related boards, subtopics, and trending search phrases. The request requires either a numeric topic identifier or a Pinterest ideas page URL.

### Use cases

- Track follower counts and search volumes for specific content categories.
- Map category taxonomies by extracting related topics and subtopics.
- Identify current trending search queries within a particular interest area.
- Find active boards associated with a target subject.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/topic-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic_id": "918530398158"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic_id` | string | Yes | A numeric topic ID, or a topic page link https://www.pinterest.com/ideas/<name>/<ID>/. IDs come from topic_categories, the topic_ids of trend_reports, and the related topic lists in topic_info. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_info",
  "platform": "pinterest",
  "results": {
    "breadcrumbs": [
      {
        "id": "918530398158",
        "name": "Food And Drink",
        "url": "https://www.pinterest.com/ideas/food-and-drink/918530398158/"
      }
    ],
    "collected_at": "2026-12-27T18:15:18+00:00",
    "description": "Meal prep doesn't have to be boring. Get inspired by fresh seasonal recipes, stunning food photography, and more.",
    "follower_count": 243892317,
    "id": "918530398158",
    "is_keyword_page": false,
    "name": "Food and Drink",
    "platform": "pinterest",
    "related_boards": [
      {
        "cover_url": "https://i.pinimg.com/200x150/8d/6c/34/8d6c342ba8a90757a4057150271c1dea.jpg",
        "id": "1102959833682630929",
        "name": "Food 🥪",
        "pin_count": 34,
        "url": "https://www.pinterest.com/sakshimadhavi7567/food/"
      }
    ],
    "related_topics": [
      {
        "id": "934957388135",
        "name": "Dessert Recipes",
        "url": "https://www.pinterest.com/ideas/dessert-recipes/934957388135/"
      }
    ],
    "search_count": 520111,
    "subtopics": [
      {
        "id": "926429843084",
        "name": "Food and Drink Aesthetic",
        "url": "https://www.pinterest.com/ideas/food-and-drink-aesthetic/926429843084/"
      }
    ],
    "trending_searches": [
      "Health Aesthetic"
    ],
    "trending_topics": [
      {
        "id": "905669598376",
        "name": "summer crockpot recipes",
        "url": "https://www.pinterest.com/ideas/summer-crockpot-recipes/905669598376/"
      }
    ],
    "updated_at": "2026-12-26T21:16:09+00:00",
    "url": "https://www.pinterest.com/ideas/food-and-drink/918530398158/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the topic. |
| `results.name` | The display name of the topic. |
| `results.follower_count` | The total number of accounts following the topic. |
| `results.search_count` | The search volume metric recorded for the topic. |
| `results.related_boards[].name` | The title of a board associated with the topic. |
| `results.subtopics[].name` | The name of a narrower topic linked to this category. |
| `results.trending_searches[]` | A popular search query associated with this topic. |
| `results.trending_topics[].name` | The title of an emerging topic related to this category. |

### Notes

- The topic_id parameter accepts either a numeric ID string or a full URL matching the pattern https://www.pinterest.com/ideas/<name>/<ID>/.
- Topic identifiers can be gathered from category listings, trend reports, or nested subtopic entries.
- No pagination is supported; the response returns a preset selection of related boards, subtopics, and trends.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/topic-info.json`](../../../catalog/models/pinterest/topic-info.json) · Store page: https://www.sandbase.ai/model/pinterest/topic-info
