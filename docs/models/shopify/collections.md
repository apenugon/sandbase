# Shopify Store Product Collections API: pricing, parameters and code examples

`shopify/collections` · data API · Shopify · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/shopify.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=shopify%2Fcollections#inspect)

**Price:** $0.097188 per run in this example (actual price may vary) · **Modes:** sync

List product collections from any public Shopify store using its domain.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.097188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.097188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=shopify%2Fcollections#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=shopify%2Fcollections#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopify/collections", "domain": "allbirds.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('shopify/collections', {'domain': 'allbirds.com'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("shopify/collections", {
  "domain": "allbirds.com"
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
	result, err := c.Run(ctx, "shopify/collections", sandbase.Params{
		"domain": "allbirds.com",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/shopify/collections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `domain` | string | yes | The store's own domain, such as allbirds.com; a link with https:// or www. also works.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same domain. Each page is one call, and the last page has no next_page_token.  |

## Details

This endpoint returns product collections belonging to a given Shopify storefront, including product totals, category handles, and direct links. It requires the store domain and supports token-based pagination for large catalogs. Stores that are private or unreachable return empty results.

### Use cases

- Map the category structure and merchandising hierarchy of competitor stores.
- Monitor changes in collection sizes and catalog breadth over time.
- Extract direct collection URLs to index merchant navigation pathways.
- Identify empty or inactive collections that contain zero items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/shopify/collections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"domain": "allbirds.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `domain` | string | Yes | The store's own domain, such as allbirds.com; a link with https:// or www. also works. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same domain. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "collections",
  "count": 250,
  "next_page_token": "pt1.wWaQAgleu5Mr-f-ectbi0Szzv38eY_PVk5K38IozbsGwgPLlzq4huLQ7Rwu4-hiIvtXP4IfjUUmH0QLDqtZiNxc8jC6aPtnbuM1PEKkyyVTQ4M0jD2b9hHZ1qxIKBZSans7EDa66Fiu8K-rbIhXjAg3wc...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "shopify",
  "results": [
    {
      "collected_at": "2026-12-27T14:55:07+00:00",
      "collection_id": "263506919504",
      "handle": "109-tree-dashers-for-outlet-discount-code",
      "platform": "shopify",
      "product_count": 0,
      "published_at": "2022-07-11T07:39:16-07:00",
      "rank": 1,
      "title": "$109 Tree Dashers for Outlet Discount Code",
      "updated_at": "2026-07-08T13:39:47-07:00",
      "url": "https://allbirds.com/collections/109-tree-dashers-for-outlet-discount-code"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of collection records returned in the current response. |
| `next_page_token` | Pagination token to provide in subsequent requests for the next page of collections. |
| `pagination.has_more` | Flag showing whether more collection pages are available. |
| `results[].collection_id` | Unique numeric identifier for the collection. |
| `results[].handle` | URL slug assigned to the collection. |
| `results[].product_count` | Total number of items belonging to the collection. |
| `results[].rank` | Position index of the collection within the store results. |
| `results[].title` | Display name of the collection. |
| `results[].url` | Full web link to the collection page on the merchant site. |

### Notes

- The domain parameter accepts a bare hostname like allbirds.com or full links including https:// and www prefixes.
- Each page delivers up to 250 collections; provide next_page_token as page_token to fetch subsequent pages.
- Stores with private catalogs, non-Shopify platforms, or unreachable addresses return no records with empty_reason set to store_not_open.

### Pricing

$0.097188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/shopify/collections.json`](../../../catalog/models/shopify/collections.json) · Store page: https://www.sandbase.ai/model/shopify/collections
