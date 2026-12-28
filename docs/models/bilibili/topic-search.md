# Bilibili Topic Search API: pricing, parameters and code examples

`bilibili/topic-search` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Ftopic-search#inspect)

**Price:** $0.035979 per run in this example (actual price may vary) · **Modes:** sync

Search for Bilibili community topics using a keyword. Returns up to 20 matching topic records with their IDs, descriptions, view counts, and discussion counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.035979 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.035979)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftopic-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ftopic-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/topic-search", "keyword": "原神"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/topic-search', {'keyword': '原神'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/topic-search", {
  "keyword": "原神"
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
	result, err := c.Run(ctx, "bilibili/topic-search", sandbase.Params{
		"keyword": "原神",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/topic-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search term, up to 100 characters, usually in Chinese. One call returns up to 20 topics.  |

## Details

This endpoint retrieves topic records matching a submitted search query on Bilibili. It requires a keyword string of up to 100 characters, typically in Chinese. Each result provides topic identifiers, metadata, engagement metrics, and web URLs.

### Use cases

- Find topic IDs to query topic details or activity streams in downstream endpoints.
- Monitor discussion activity and view counts for specific community tags.
- Identify related topics surrounding a specific video game, anime, or brand name.
- Compare audience engagement metrics across competing community subjects.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/topic-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "原神"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search term, up to 100 characters, usually in Chinese. One call returns up to 20 topics. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_search",
  "count": 14,
  "platform": "bilibili",
  "results": [
    {
      "description": "重要的事情说三遍！原神原神原神！原神启动！",
      "discussion_count": 790175,
      "id": "61457",
      "name": "原神原神原神",
      "platform": "bilibili",
      "url": "https://www.bilibili.com/v/topic/detail/?topic_id=61457",
      "view_count": 321268564
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of topic records returned in the response. |
| `results[].id` | Unique numeric identifier for the topic. |
| `results[].name` | Display title of the topic. |
| `results[].description` | Summary or explanatory text displayed on the topic page. |
| `results[].discussion_count` | Total count of discussions associated with the topic. |
| `results[].view_count` | Total count of views accumulated by the topic. |
| `results[].url` | Direct web link to the topic detail page on Bilibili. |

### Notes

- The keyword parameter supports up to 100 characters, usually in Chinese.
- Each request returns at most 20 topic entries.
- Search matching is loose, so verify the topic name in the results for exact relevance.
- The returned topic id values can be used in topic info and dynamic feed requests.

### Pricing

$0.035979 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/topic-search.json`](../../../catalog/models/bilibili/topic-search.json) · Store page: https://www.sandbase.ai/model/bilibili/topic-search
