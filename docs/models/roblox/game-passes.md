# Roblox Game Passes API: pricing, parameters and code examples

`roblox/game-passes` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fgame-passes#inspect)

**Price:** about $0.002 per call · **Modes:** sync

What a Roblox game sells and for how many Robux: VIP passes, perks and their prices.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fgame-passes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fgame-passes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/game-passes", "place_id": 920587237}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/game-passes', {'place_id': 920587237})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/game-passes", {
  "place_id": 920587237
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
	result, err := c.Run(ctx, "roblox/game-passes", sandbase.Params{
		"place_id": 920587237,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/roblox/game-passes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Experience link such as https://www.roblox.com/games/920587237/Adopt-Me. Pass exactly one of universe_id, place_id or url.  |
| `limit` | number |  | Passes per page; defaults to 50.  |
| `cursor` | string |  | next_cursor from the previous page.  |
| `place_id` | number |  | Place id, the number in roblox.com/games/<place id>/<name>.  |
| `universe_id` | number |  | Universe id, as returned by charts and search.  |

## Details

This API returns the catalog of game passes sold within a Roblox experience, including pass names, descriptions, Robux prices, and availability. It requires exactly one target identifier: a universe ID, a place ID, or the full Roblox game URL. Results are paginated and return up to 100 passes per page.

### Use cases

- Track the monetization strategies and Robux pricing of competing experiences.
- Display current VIP pass benefits and prices on community wikis or fan hubs.
- Audit an experience's active game pass listings to detect off-sale or outdated perks.
- Monitor temporary event passes and reward multipliers added during seasonal updates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/game-passes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": 920587237}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. |
| `limit` | number | No | Passes per page; defaults to 50. |
| `place_id` | number | No | Place id, the number in roblox.com/games/<place id>/<name>. |
| `universe_id` | number | No | Universe id, as returned by charts and search. |
| `url` | string | No | Experience link such as https://www.roblox.com/games/920587237/Adopt-Me. Pass exactly one of universe_id, place_id or url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "experience_name": "[🎄] Adopt Me!",
  "has_more": false,
  "next_cursor": null,
  "observed_at_ms": 1798333082914,
  "records": [
    {
      "created": "2026-12-01T18:23:47.353Z",
      "description": "Unlocks 25% bonus Gingerbread for the entire Christmas 2026 event!",
      "for_sale": true,
      "icon_asset_id": 101956038973243,
      "id": 2105848696,
      "name": "1.25x Gingerbread Multiplier",
      "price_robux": 50,
      "updated": "2026-12-05T17:33:08.9Z",
      "url": "https://www.roblox.com/game-pass/2105848696"
    }
  ],
  "universe_id": 383310974
}
```

### Response fields

| Field | Meaning |
|---|---|
| `experience_name` | The title of the Roblox experience hosting the passes. |
| `records[].id` | The unique numeric identifier of the game pass. |
| `records[].name` | The display name of the game pass. |
| `records[].description` | The perk description and access details written by the creator. |
| `records[].for_sale` | Indicates whether the game pass is currently purchasable. |
| `records[].price_robux` | The purchase cost of the game pass in Robux. |
| `records[].icon_asset_id` | The numeric asset ID used to display the game pass badge icon. |
| `records[].created` | The ISO 8601 timestamp representing when the game pass was first created. |
| `has_more` | Boolean flag indicating if more game passes remain on subsequent pages. |
| `next_cursor` | Pagination token to pass into the cursor parameter for the next page, or null if on the last page. |

### Notes

- Requests must include exactly one of universe_id, place_id, or url.
- Pagination defaults to 50 records per request and can be adjusted with limit up to 100.
- To find an experience's place ID or universe ID from a query, use [roblox/search](/apis/roblox/search) or view general stats with [roblox/experience](/apis/roblox/experience).
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/game-passes.json`](../../../catalog/models/roblox/game-passes.json) · Store page: https://www.sandbase.ai/model/roblox/game-passes
