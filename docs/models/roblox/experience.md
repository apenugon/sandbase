# Roblox Experience API: pricing, parameters and code examples

`roblox/experience` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fexperience#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Stats and details for a specific Roblox game: how many are playing now, total visits, favorites, rating, who made it, when it was last updated.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fexperience#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fexperience#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/experience", "place_id": 920587237}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/experience', {'place_id': 920587237})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/experience", {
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
	result, err := c.Run(ctx, "roblox/experience", sandbase.Params{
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

Same call via the path form: `POST /v1/api/roblox/experience` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Experience link such as https://www.roblox.com/games/920587237/Adopt-Me. Pass exactly one of universe_id, place_id or url.  |
| `place_id` | number |  | Place id, the number in roblox.com/games/<place id>/<name>.  |
| `universe_id` | number |  | Universe id, as returned by charts and search.  |

## Details

Returns profile details, engagement metrics, and server settings for a single Roblox experience. Requests require exactly one identifier: a place ID, a universe ID, or a full Roblox game URL.

### Use cases

- Monitor active concurrent players and total lifetime visits for a specific game over time.
- Verify the creator identity, group status, and verification badge of an experience.
- Retrieve game metadata including title, genre, subgenre, and icon asset URLs for an external catalog.
- Calculate player sentiment by tracking upvotes, downvotes, and like ratios.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/experience" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": 920587237}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `place_id` | number | No | Place id, the number in roblox.com/games/<place id>/<name>. |
| `universe_id` | number | No | Universe id, as returned by charts and search. |
| `url` | string | No | Experience link such as https://www.roblox.com/games/920587237/Adopt-Me. Pass exactly one of universe_id, place_id or url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "copying_allowed": false,
  "created": "2017-07-14T19:26:21.347Z",
  "creator": {
    "id": 295182,
    "name": "Uplift Games",
    "type": "group",
    "url": "https://www.roblox.com/communities/295182",
    "verified": true
  },
  "description": "Adopt and raise 🐶🦄👶, trade and collect legendary pets, build your dream home, and roleplay with friends!\n\n🎄 Christmas Celebrations! 🎄\n🦄 Adopt an Aurelicorn!\n...",
  "down_votes": 1519989,
  "favorites": 30076839,
  "genre": "Roleplay & Avatar Sim",
  "icon_url": "https://tr.rbxcdn.com/180DAY-36b8b0ef2dc6037a4698801cc7ce4896/512/512/Image/Png/noFilter",
  "like_ratio": 86.5,
  "max_players": 35,
  "name": "[🎄] Adopt Me!",
  "observed_at_ms": 1798333083624,
  "playing": 368926,
  "price_robux": null,
  "private_servers_allowed": false,
  "root_place_id": 920587237,
  "subgenre": "Pet Care",
  "universe_id": 383310974,
  "up_votes": 9724163,
  "updated": "2026-12-26T18:00:02.014Z",
  "url": "https://www.roblox.com/games/920587237",
  "visits": 46024423098
}
```

### Response fields

| Field | Meaning |
|---|---|
| `universe_id` | The unique numerical identifier for the overall game universe. |
| `root_place_id` | The numerical ID of the primary starter place for the experience. |
| `creator.type` | The account classification of the experience creator, such as 'group' or 'user'. |
| `creator.verified` | Boolean indicating whether the creator account has a verified status badge. |
| `playing` | The number of concurrent players active in the experience at the time of observation. |
| `visits` | The total cumulative number of player sessions since creation. |
| `like_ratio` | The percentage of total votes that are positive, expressed as a float. |
| `price_robux` | The access price in Robux, or null if the experience is free to play. |
| `max_players` | The maximum number of simultaneous players permitted in a single game server. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the metrics were recorded. |

### Notes

- You must provide exactly one of place_id, universe_id, or url in the request body.
- Timestamps in fields such as created and updated use ISO 8601 UTC format strings.
- To find experiences by keyword or browse ranked lists, use [roblox/search](/apis/roblox/search) or [roblox/charts](/apis/roblox/charts).
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/experience.json`](../../../catalog/models/roblox/experience.json) · Store page: https://www.sandbase.ai/model/roblox/experience
