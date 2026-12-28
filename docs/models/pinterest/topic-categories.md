# Pinterest Topic Categories API: pricing, parameters and code examples

`pinterest/topic-categories` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftopic-categories#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List featured topic categories on Pinterest along with category identifiers, ranks, and cover images without requiring input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftopic-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftopic-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/topic-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/topic-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/topic-categories", {});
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
	result, err := c.Run(ctx, "pinterest/topic-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/topic-categories` with the body above minus `model`.

## Details

This endpoint returns top-level topic categories displayed on Pinterest. Each entry includes the category name, identifier, rank position, representative cover image, and link. The endpoint requires no input parameters.

### Use cases

- Populate category navigation menus or tags in content curation tools.
- Retrieve topic IDs for downstream queries on specific Pinterest themes.
- Display curated topic thumbnails and discovery links in custom interfaces.
- Track changes in category rankings over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/topic-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_categories",
  "count": 14,
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:15+00:00",
      "id": "926418586452",
      "image_url": "https://i.pinimg.com/474x/b6/f3/f8/b6f3f8b0a383e0ed3fb1599a81482a19.jpg",
      "name": "New Years Eve",
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/ideas/new-years-eve/926418586452/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of topic categories returned in the response. |
| `results[].id` | Unique numeric identifier of the topic category. |
| `results[].name` | Name of the topic category. |
| `results[].rank` | Position rank of the category. |
| `results[].image_url` | Direct URL to the preview image representing the category. |
| `results[].url` | Direct web URL to the topic page on Pinterest. |
| `results[].collected_at` | Timestamp indicating when the category record was captured. |

### Notes

- This endpoint requires no request parameters.
- Categories are ordered by their rank value.
- Results reflect standard top-level Pinterest idea categories.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/topic-categories.json`](../../../catalog/models/pinterest/topic-categories.json) · Store page: https://www.sandbase.ai/model/pinterest/topic-categories
