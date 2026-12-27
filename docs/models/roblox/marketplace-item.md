# Roblox Marketplace Item API: pricing, parameters and code examples

`roblox/marketplace-item` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fmarketplace-item#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Price and details of a specific Roblox avatar item or bundle, including what a limited item resells for.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/marketplace-item"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/marketplace-item', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("roblox/marketplace-item", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "roblox/marketplace-item", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/roblox/marketplace-item` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Marketplace link. Pass exactly one of asset_id, bundle_id or url.  |
| `asset_id` | number |  | Asset id, the number in roblox.com/catalog/<id>/<name>.  |
| `bundle_id` | number |  | Bundle id, the number in roblox.com/bundles/<id>/<name>.  |

## Details

This API returns metadata, pricing, stock levels, and creator details for a single Roblox avatar catalog asset or bundle. Requests require exactly one identifier: an asset ID, a bundle ID, or a complete Roblox marketplace URL. For limited-edition items, the response also details historical quantities and the lowest active resale price in Robux.

### Use cases

- Track the lowest secondary-market resale price of limited collectible items over time.
- Display catalog metadata, creator attribution, and asset types within an avatar showcase application.
- Monitor stock depletion and on-sale status for newly dropped limited items.
- Fetch item names and original Robux prices given a pasted Roblox catalog link.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/marketplace-item" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asset_id": 1029025}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asset_id` | number | No | Asset id, the number in roblox.com/catalog/<id>/<name>. |
| `bundle_id` | number | No | Bundle id, the number in roblox.com/bundles/<id>/<name>. |
| `url` | string | No | Marketplace link. Pass exactly one of asset_id, bundle_id or url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asset_type_id": 8,
  "bundle_items": null,
  "bundle_type": null,
  "created": "2007-05-31T06:08:53.027Z",
  "creator": {
    "id": 1,
    "name": "Roblox",
    "type": "user",
    "url": "https://www.roblox.com/users/1/profile",
    "verified": true
  },
  "description": "A black felt fedora. Ideal for 1920s journalists, detectives, and Linux hackers. This hat demonstrates good taste and exudes class.",
  "for_sale": false,
  "id": 1029025,
  "is_limited": true,
  "item_type": "asset",
  "lowest_resale_price_robux": 519990,
  "name": "The Classic ROBLOX Fedora",
  "observed_at_ms": 1798333082661,
  "price_robux": 900,
  "remaining": 0,
  "sales": 0,
  "total_quantity": 10647,
  "updated": "2021-05-25T02:09:30.98Z",
  "url": "https://www.roblox.com/catalog/1029025"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numeric identifier for the catalog asset or bundle. |
| `name` | The display name of the marketplace item. |
| `is_limited` | Boolean flag indicating whether the item is a limited collectible available for player resale. |
| `price_robux` | The original store purchase price of the item denominated in Robux. |
| `lowest_resale_price_robux` | The lowest active secondary-market listing price in Robux for a limited item. |
| `total_quantity` | The total number of copies produced or in circulation for this item. |
| `creator.name` | The username or group name of the entity that authored the item. |
| `for_sale` | Boolean indicating whether the item is actively available for purchase from the primary shop. |
| `created` | The ISO 8601 timestamp when the item was first published to the marketplace. |

### Notes

- Requests must provide exactly one lookup field among asset_id, bundle_id, or url.
- Bundle-specific keys like bundle_items and bundle_type return null when querying standard asset items.
- To discover item IDs by keyword or category, use [roblox/marketplace-search](/apis/roblox/marketplace-search).
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/marketplace-item.json`](../../../catalog/models/roblox/marketplace-item.json) · Store page: https://www.sandbase.ai/model/roblox/marketplace-item
