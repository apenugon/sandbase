# Steam Game Prices API: pricing, parameters and code examples

`steam/game-prices` · data API · Steam · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/steam.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=steam%2Fgame-prices#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Compare prices or discounts for a batch of known appids in one storefront country.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=steam%2Fgame-prices#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=steam%2Fgame-prices#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steam/game-prices", "appids": [1245620, 730]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('steam/game-prices', {'appids': [1245620, 730]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("steam/game-prices", {
  "appids": [
    1245620,
    730
  ]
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
	result, err := c.Run(ctx, "steam/game-prices", sandbase.Params{
		"appids": []any{1245620, 730},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/steam/game-prices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `appids` | array | yes | Appids to price, 1 to 20.  |
| `country` | string |  | ISO 3166-1 alpha-2 storefront country (cc); prices and currency follow it. Default US. Pattern: ^[A-Za-z]{2}$.  |
| `language` | string |  | Steam language name for localized text, e.g. english, german, french. Default english. Pattern: ^[a-z]{2,20}$.  |

## Details

This API returns current regional prices, discount percentages, and store links for up to 20 Steam games in a single request. It requires an array of numeric Steam application IDs and optionally accepts storefront country and language parameters.

### Use cases

- Check current discounts and sale prices for games on a user's wishlist.
- Compare base and discounted pricing across different regional Steam storefronts.
- Identify whether specific games are free-to-play, unreleased, or available for purchase.
- Enrich game lists from catalog endpoints with real-time purchasing links and price information.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/steam/game-prices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"appids": [1245620, 730]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `appids` | array<number> | Yes | Appids to price, 1 to 20. |
| `country` | string | No | ISO 3166-1 alpha-2 storefront country (cc); prices and currency follow it. Default US. Pattern: ^[A-Za-z]{2}$. |
| `language` | string | No | Steam language name for localized text, e.g. english, german, french. Default english. Pattern: ^[a-z]{2,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 2,
  "country": "US",
  "found_count": 2,
  "items": [
    {
      "appid": 1245620,
      "found": true,
      "price": {
        "currency": "USD",
        "discount_percent": 35,
        "final": 3899,
        "final_formatted": "$38.99",
        "initial": 5999,
        "initial_formatted": "$59.99"
      },
      "store_url": "https://store.steampowered.com/app/1245620/"
    }
  ],
  "observed_at_ms": 1798333181438
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | The two-letter ISO 3166-1 alpha-2 country code of the storefront applied to the prices. |
| `items[].appid` | The numeric Steam application identifier. |
| `items[].found` | True if the application ID exists on Steam; false if the ID is unrecognized. |
| `items[].price` | Object containing price and discount details, or null if the game is free, unreleased, or not sold in the selected country. |
| `items[].price.currency` | Three-letter currency code used for the game's prices. |
| `items[].price.discount_percent` | Current discount percentage applied to the game as an integer. |
| `items[].price.final` | Current discounted purchase price expressed in the smallest currency unit, such as cents. |
| `items[].price.initial` | Standard base price before discounts expressed in the smallest currency unit, such as cents. |
| `items[].store_url` | Direct URL to the title's page on the Steam store. |
| `observed_at_ms` | Unix timestamp in milliseconds when the pricing data was captured. |

### Notes

- The request accepts between 1 and 20 numeric IDs in the `appids` array.
- If an app is free, unreleased, or unavailable in the target storefront, `found` remains true while `price` returns null.
- The API fails with a `not_found` error only when none of the requested `appids` are valid.
- You can discover application IDs to query using [steam/top-sellers](/apis/steam/top-sellers) or [steam/browse-games](/apis/steam/browse-games).
- Data comes from Steam and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/steam/game-prices.json`](../../../catalog/models/steam/game-prices.json) · Store page: https://www.sandbase.ai/model/steam/game-prices
