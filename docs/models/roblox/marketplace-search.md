# Roblox Marketplace Search API: pricing, parameters and code examples

`roblox/marketplace-search` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fmarketplace-search#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Find Roblox avatar items or bundles and their Robux prices, popularity and limited status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fmarketplace-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fmarketplace-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/marketplace-search", "query": "hat"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/marketplace-search', {'query': 'hat'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/marketplace-search", {
  "query": "hat"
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
	result, err := c.Run(ctx, "roblox/marketplace-search", sandbase.Params{
		"query": "hat",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/roblox/marketplace-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Defaults to relevance. favorited puts the most favorited first.  |
| `limit` | number |  | Items per page; defaults to 30.  |
| `query` | string | yes | Keywords, such as red cap or korblox.  |
| `cursor` | string |  | next_cursor from the previous page.  |

## Details

This API searches Roblox's avatar marketplace for catalog items such as clothing, accessories, animations, and bundles using keyword queries. It returns matching items alongside their Robux pricing, favorite counts, creator details, and collectible status. Requests take a query string, optional sort criteria, and pagination parameters.

### Use cases

- Find avatar accessories or clothing items matching specific keyword searches.
- Track primary purchase prices and resale prices in Robux for catalog items.
- Identify trending or popular catalog items by sorting search queries by favorites.
- Retrieve catalog asset IDs and bundle IDs to fetch full item records via [roblox/marketplace-item](/apis/roblox/marketplace-item).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/marketplace-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "hat"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. |
| `limit` | number | No | Items per page; defaults to 30. |
| `query` | string | Yes | Keywords, such as red cap or korblox. |
| `sort` | string | No | Defaults to relevance. favorited puts the most favorited first. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "has_more": true,
  "next_cursor": "2_1_3c22e2a7fd588c1767c454bd177ddb0c",
  "observed_at_ms": 1798333083426,
  "query": "hat",
  "records": [
    {
      "asset_type_id": 8,
      "bundle_type_id": null,
      "category": "Head Accessories",
      "created": "2026-04-26T13:45:02.925Z",
      "creator": {
        "id": 403194550,
        "name": "WOW Items",
        "type": "group",
        "url": "https://www.roblox.com/communities/403194550",
        "verified": false
      },
      "description": "Get the normal positioned one here! \n\nhttps://www.roblox.com/catalog/98521323359319/Wasteland-Detailed-Hat",
      "favorites": 158,
      "id": 84021698735982,
      "item_type": "asset",
      "lowest_price_robux": 105,
      "lowest_resale_price_robux": null,
      "name": "Hat",
      "price_robux": 105,
      "restrictions": [],
      "status": [],
      "total_quantity": null,
      "url": "https://www.roblox.com/catalog/84021698735982"
    }
  ],
  "sort": "relevance"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_more` | A boolean indicating whether additional pages of search results are available. |
| `next_cursor` | The pagination token string to pass into the cursor parameter for the next page of results. |
| `records[].id` | The unique numeric identifier for the catalog asset or bundle. |
| `records[].item_type` | The type of catalog entry, such as asset or bundle. |
| `records[].category` | The catalog classification category for the item, such as Head Accessories. |
| `records[].creator.name` | The display name of the user or group that created the item. |
| `records[].price_robux` | The item's current standard retail price in Robux. |
| `records[].lowest_resale_price_robux` | The lowest secondary market resale price in Robux, or null if the item has no active resales. |
| `records[].favorites` | The total number of users who added the catalog item to their favorites. |
| `records[].created` | The ISO 8601 timestamp representing when the catalog item was originally uploaded. |

### Notes

- Pagination is cursor-based; pass the next_cursor string from the response into the cursor parameter of the following request.
- Page sizes can be configured between 10 and 120 items using the limit parameter, which defaults to 30.
- To retrieve comprehensive details for an individual item returned in records, look up its ID using [roblox/marketplace-item](/apis/roblox/marketplace-item).
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/marketplace-search.json`](../../../catalog/models/roblox/marketplace-search.json) · Store page: https://www.sandbase.ai/model/roblox/marketplace-search
