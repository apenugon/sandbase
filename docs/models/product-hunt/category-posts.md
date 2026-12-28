# Product Hunt Latest Category Launches API: pricing, parameters and code examples

`product-hunt/category-posts` · data API · Product Hunt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-hunt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-hunt%2Fcategory-posts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent product launches for a specific Product Hunt category. Requires a valid category slug and accepts an optional result count limit.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Fcategory-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Fcategory-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-hunt/category-posts", "category": "developer-tools"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-hunt/category-posts', {'category': 'developer-tools'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-hunt/category-posts", {
  "category": "developer-tools"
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
	result, err := c.Run(ctx, "product-hunt/category-posts", sandbase.Params{
		"category": "developer-tools",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-hunt/category-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `category` | string | yes | One of 18 categories, such as artificial-intelligence, developer-tools, saas or marketing; others are rejected before any charge.  |

## Details

This endpoint returns up to 50 of the most recent launches within a designated Product Hunt category. It requires a category slug such as developer-tools, saas, or artificial-intelligence. You can also specify a limit parameter to restrict the total number of returned entries.

### Use cases

- Track new software and developer tools launched within specific industry verticals.
- Collect recent product taglines and maker names for market research.
- Harvest product identifiers for deeper data retrieval through detail endpoints.
- Power automated feeds showing new additions across selected tech sectors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-hunt/category-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "developer-tools"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | One of 18 categories, such as artificial-intelligence, developer-tools, saas or marketing; others are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_posts",
  "count": 50,
  "platform": "producthunt",
  "results": [
    {
      "badge_url": "https://api.producthunt.com/widgets/embed-image/v1/featured.svg?post_id=1384790",
      "card_url": "https://cards.producthunt.com/cards/posts/1384790",
      "category": "developer-tools",
      "id": "1384790",
      "maker": "Yahia Bakour",
      "name": "Blood Browser",
      "platform": "producthunt",
      "posted_at": "2026-12-27T04:13:34+00:00",
      "rank": 1,
      "slug": "blood-browser",
      "tagline": "A 26 MB headless browser written from scratch in Blood",
      "updated_at": "2026-12-27T08:33:45+00:00",
      "url": "https://www.producthunt.com/products/blood-browser"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of launch items returned in the response. |
| `results[].id` | The unique numeric identifier of the product launch. |
| `results[].name` | The display name of the launched product. |
| `results[].slug` | The URL slug associated with the product. |
| `results[].tagline` | A short summary description of the product. |
| `results[].maker` | The name of the maker who listed the launch. |
| `results[].rank` | The ordinal rank position of the item within the retrieved category list. |
| `results[].posted_at` | The ISO 8601 timestamp when the launch entry was posted. |
| `results[].url` | The web address for the product page on Product Hunt. |

### Notes

- The category parameter must match one of the 18 valid category slugs, such as developer-tools, artificial-intelligence, saas, or marketing.
- The maximum number of items returned per call is 50; supplying a limit only cuts the response down to that ceiling.
- Vote numbers are omitted from these records and require inspecting the post detail endpoint using the item id.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-hunt/category-posts.json`](../../../catalog/models/product-hunt/category-posts.json) · Store page: https://www.sandbase.ai/model/product-hunt/category-posts
