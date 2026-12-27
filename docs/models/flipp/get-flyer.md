# Flipp Get Flyer API: pricing, parameters and code examples

`flipp/get-flyer` · data API · Flipp · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flipp.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flipp%2Fget-flyer#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Reading a retailer's weekly ad item by item.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flipp/get-flyer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flipp/get-flyer', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("flipp/get-flyer", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "flipp/get-flyer", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/flipp/get-flyer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum items returned.  |
| `flyer_id` | number |  | Flyer id from search_deals or list_flyers.  |
| `merchant` | string |  | Retailer whose current flyer to read near postal_code; an exact name match wins over substring matches.  |
| `postal_code` | string |  | US ZIP code (10001, ZIP+4 accepted) or Canadian postal code (M5V 2T6); the format picks the US or Canadian Flipp catalogue.  |

## Details

This API retrieves item-level data from a single retailer weekly ad or circular, including product names, brands, prices, validity windows, and page numbers. You can query a flyer directly using a specific flyer identifier, or by specifying a retailer name alongside a postal code to fetch the current active circular nearby. Lookups by merchant also return other active flyers for that retailer in the specified area.

### Use cases

- Extract every discounted product and its advertised price from a specific weekly circular.
- Monitor active promotions for a target retailer near a given postal code.
- Map circular items to specific printed flyer pages and promotional images for display.
- Detect additional concurrent circulars available for the same retailer in a regional market.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flipp/get-flyer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 20, "merchant": "Ollie's Bargain Outlet", "postal_code": "10001"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `flyer_id` | number | No | Flyer id from search_deals or list_flyers. |
| `limit` | number | No | Maximum items returned. |
| `merchant` | string | No | Retailer whose current flyer to read near postal_code; an exact name match wins over substring matches. |
| `postal_code` | string | No | US ZIP code (10001, ZIP+4 accepted) or Canadian postal code (M5V 2T6); the format picks the US or Canadian Flipp catalogue. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "flyer": {
    "available_to": "2026-12-27T21:00:59-05:00",
    "categories": [
      "General Merchandise"
    ],
    "flyer_id": 8286909,
    "merchant": "Ollie's Bargain Outlet",
    "merchant_id": 2261,
    "merchant_logo": "http://images.wishabi.net/merchants/216841d7-d024-4ab0-8254-2ae08fcb25fb/mini_magick20230628-1-c8w49z.png",
    "name": "Current Flyer",
    "thumbnail_url": "http://f.wishabi.net/flyers/8286909/web_organic/1797538631.jpg",
    "valid_from": "2026-12-21T00:00:00-05:00",
    "valid_to": "2026-12-27T21:00:59-05:00"
  },
  "item_total": 41,
  "items": [
    {
      "brand": "Welch's",
      "discount_percent": null,
      "image_url": "http://f.wishabi.net/page_items/444084657/1797540027/extra_large.jpg",
      "item_id": 1062397840,
      "kind": "product",
      "name": "WELCH'S CHRISTMAS FRUIT SNACKS",
      "page": 1,
      "price": 3.49,
      "retailer_url": null,
      "valid_from": "2026-12-21T00:00:00-05:00",
      "valid_to": "2026-12-27T21:00:59-05:00"
    }
  ],
  "observed_at_ms": 1798333409469,
  "other_flyers": [
    {
      "flyer_id": 8291232,
      "name": "Current Flyer",
      "valid_from": "2026-12-22T00:00:00-05:00",
      "valid_to": "2026-12-29T21:00:59-05:00"
    }
  ],
  "source_url": "https://backflipp.wishabi.com/flipp/flyers/8286909"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `flyer.flyer_id` | Unique numeric identifier for the circular. |
| `flyer.valid_from` | ISO 8601 timestamp marking when the flyer promotions begin. |
| `flyer.valid_to` | ISO 8601 timestamp marking when the flyer promotions expire. |
| `items[].item_id` | Unique numeric identifier for the individual advertised item. |
| `items[].name` | Product title or description as written in the circular. |
| `items[].price` | Advertised sale price as a decimal number. |
| `items[].page` | 1-based integer index of the circular page where the item appears. |
| `other_flyers[].flyer_id` | Identifier for another active circular available for the same retailer in the specified postal area. |

### Notes

- Supply either a `flyer_id` obtained from [flipp/list-flyers](/apis/flipp/list-flyers) or [flipp/search-deals](/apis/flipp/search-deals), or a `merchant` name together with a `postal_code`.
- The `postal_code` accepts 5-digit US ZIP codes (including ZIP+4) or Canadian postal codes (such as 'M5V 2T6'), with the format selecting between US and Canadian circular catalogues.
- Flyers expire after their promotional window ends, after which querying an outdated `flyer_id` returns no data.
- The `limit` parameter caps the number of records returned in the `items` array, while `item_total` reflects the total items available in the circular.
- Data comes from Flipp and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flipp/get-flyer.json`](../../../catalog/models/flipp/get-flyer.json) · Store page: https://www.sandbase.ai/model/flipp/get-flyer
