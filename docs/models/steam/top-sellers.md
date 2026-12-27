# Steam Top Sellers API: pricing, parameters and code examples

`steam/top-sellers` · data API · Steam · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/steam.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=steam%2Ftop-sellers#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Best-selling games this week in a country, with prices.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steam/top-sellers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('steam/top-sellers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("steam/top-sellers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "steam/top-sellers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/steam/top-sellers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | number |  | Ranks per page, 1 to 100. Default 20.  |
| `start` | number |  | Zero-based rank offset; use next_start from the previous page.  |
| `country` | string |  | ISO 3166-1 alpha-2 storefront country (cc); prices and currency follow it. Default US. Pattern: ^[A-Za-z]{2}$.  |
| `language` | string |  | Steam language name for localized text, e.g. english, german, french. Default english. Pattern: ^[a-z]{2,20}$.  |

## Details

This API retrieves Steam's weekly top-selling games and hardware charts by storefront country. It returns ranked items with release metadata, developer info, store links, and localized purchase options. Requests accept optional parameters for country code, interface language, result count, and pagination offset.

### Use cases

- Display regional weekly sales leaderboards for PC gaming storefronts.
- Track price changes and active discounts on currently trending Steam titles.
- Identify top-selling hardware models and game editions within a specific country.
- Monitor how newly released or free-to-play games rank against paid titles week over week.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/steam/top-sellers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"count": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Ranks per page, 1 to 100. Default 20. |
| `country` | string | No | ISO 3166-1 alpha-2 storefront country (cc); prices and currency follow it. Default US. Pattern: ^[A-Za-z]{2}$. |
| `language` | string | No | Steam language name for localized text, e.g. english, german, french. Default english. Pattern: ^[a-z]{2,20}$. |
| `start` | number | No | Zero-based rank offset; use next_start from the previous page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "country": "US",
  "items": [
    {
      "appid": 2694490,
      "coming_soon": false,
      "developers": [
        "Grinding Gear Games"
      ],
      "header_image": "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2694490/4de5b38ea6defe96eb537cc99c001075aefd94a3/header.jpg?t=1797984923",
      "is_free": true,
      "name": "Path of Exile 2",
      "price": null,
      "publishers": [
        "Grinding Gear Games"
      ],
      "rank": 1,
      "release_date": 1797012583,
      "short_description": "Path of Exile 2 is a next generation Action RPG from Grinding Gear Games, featuring co-op for up to six players. Set years after the original Path of Exile, ...",
      "store_url": "https://store.steampowered.com/app/2694490/",
      "type": 0
    }
  ],
  "next_start": 10,
  "observed_at_ms": 1798333183283,
  "start": 0,
  "week_start": 1797292800
}
```

### Response fields

| Field | Meaning |
|---|---|
| `week_start` | Unix timestamp in seconds marking the beginning of the chart's tracking week. |
| `items[].rank` | Sales rank position for the item during the selected week, starting at 1. |
| `items[].appid` | Steam application identifier for the title or hardware item. |
| `items[].is_free` | Boolean indicating whether the base item is free to download or play. |
| `items[].price.final` | Current purchase price in the smallest regional currency unit (for example, cents for USD), or null if free. |
| `items[].price.discount_percent` | Percentage discount applied to the purchase option, or 0 if sold at standard price. |
| `items[].release_date` | Unix timestamp in seconds representing the item's original Steam release date. |
| `next_start` | Zero-based index offset to pass into the `start` parameter for the next page of rankings. |

### Notes

- Paginate through rankings by setting `start` to the `next_start` value returned in the previous response.
- `country` must be an ISO 3166-1 alpha-2 code, which determines the returned store currency and regional pricing.
- Free-to-play items return `null` for the `price` object despite appearing in top-grossing ranks.
- To look up concurrent user volume for titles on this chart, query [steam/most-played](/apis/steam/most-played) or [steam/current-players](/apis/steam/current-players).
- Data comes from Steam and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/steam/top-sellers.json`](../../../catalog/models/steam/top-sellers.json) · Store page: https://www.sandbase.ai/model/steam/top-sellers
