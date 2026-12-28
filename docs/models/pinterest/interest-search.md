# Pinterest Interest Search API: pricing, parameters and code examples

`pinterest/interest-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Finterest-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Pinterest's official interest categories by keyword to retrieve matching taxonomy topics and their IDs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Finterest-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Finterest-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/interest-search", "keyword": "christmas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/interest-search', {'keyword': 'christmas'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/interest-search", {
  "keyword": "christmas"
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
	result, err := c.Run(ctx, "pinterest/interest-search", sandbase.Params{
		"keyword": "christmas",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/interest-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to search Pinterest's official interests for, up to 100 characters. Each row's id works as topic_id in topic_info and topic_pins.  |

## Details

This endpoint looks up official Pinterest interest topics based on a search keyword. It returns category names, taxonomy hierarchy paths, rank positions, and topic IDs. These IDs can be passed into subsequent requests to inspect specific topics or their associated pins.

### Use cases

- Discover official Pinterest interest taxonomy categories related to specific product themes.
- Retrieve topic IDs required to query Pinterest topic details and pin listings.
- Map internal product catalogs and tags to standard Pinterest topic paths.
- Analyze interest category rankings and hierarchy structures for consumer trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/interest-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "christmas"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to search Pinterest's official interests for, up to 100 characters. Each row's id works as topic_id in topic_info and topic_pins. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "interest_search",
  "count": 10,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:16:21+00:00",
      "id": "958415991991",
      "name": "Christmas",
      "path": "Event Planning > Christmas",
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/ideas/christmas/958415991991/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of interest results returned in the response. |
| `results[]` | List of matching Pinterest interest categories. |
| `results[].id` | Unique identifier for the Pinterest interest topic. |
| `results[].name` | Display name of the interest topic. |
| `results[].path` | Taxonomy hierarchy path for the category. |
| `results[].rank` | Search relevance position for the interest result. |
| `results[].url` | Direct URL to the interest topic page on Pinterest. |
| `results[].collected_at` | Timestamp indicating when the record was retrieved. |

### Notes

- The keyword parameter accepts a text string up to 100 characters.
- Each returned id functions as the topic_id parameter in related topic detail and pin endpoints.
- Results include hierarchical path strings separated by standard delimiter symbols.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/interest-search.json`](../../../catalog/models/pinterest/interest-search.json) · Store page: https://www.sandbase.ai/model/pinterest/interest-search
