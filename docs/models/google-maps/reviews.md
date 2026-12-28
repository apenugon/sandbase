# Google Maps Reviews API: pricing, parameters and code examples

`google-maps/reviews` · data API · Google Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-maps%2Freviews#inspect)

**Price:** $0.00015 per call · **Modes:** async

Get Google Maps reviews for one place with sorting, filtering, and paging.

## Pricing

- **$0.00015 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

**Input combinations**

- Provide place_id or data_id to identify the place. A review keyword alone cannot identify it.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<place_id>` with the Google place ID from a [Maps search result](search.md#call-it). If using a hexadecimal `data_id` instead, replace the entire `place_id` field.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/reviews", "place_id": "<place_id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-maps/reviews', {'place_id': '<place_id>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-maps/reviews", {
  "place_id": "<place_id>"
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
	result, err := c.Run(ctx, "google-maps/reviews", sandbase.Params{
		"place_id": "<place_id>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/google-maps/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Two-letter country code, lowercase. Default 'us'.  |
| `hl` | string |  | Language for review labels and place context. Default 'en'.  |
| `num` | integer |  | Number of reviews: 1-100 on an unfiltered first request, 1-20 on filtered or continuation requests. Default 8. range 1–100 |
| `query` | string |  | Only reviews matching this free-text query. Cannot be combined with topic_id.  |
| `data_id` | string |  | Hexadecimal Maps feature ID in the form '0x123:0x456'. Required unless place_id is supplied.  |
| `sort_by` | string |  | Review order. Default 'qualityScore'. one of: `qualityScore`, `newestFirst`, `ratingHigh`, `ratingLow` |
| `place_id` | string |  | Google place ID of the business. Required unless data_id is supplied.  |
| `topic_id` | string |  | Only reviews under this topic from the topics group. Cannot be combined with query.  |
| `next_page_token` | string |  | Continuation token from pagination.next_page_token, passed back unchanged.  |
| `source_metadata` | boolean |  | Include review-provider icon and scale metadata when available.  |

## Details

Get Google Maps reviews for one place with sorting, filtering, and paging.

---
Machine-readable: [`catalog/models/google-maps/reviews.json`](../../../catalog/models/google-maps/reviews.json) · Store page: https://www.sandbase.ai/model/google-maps/reviews
