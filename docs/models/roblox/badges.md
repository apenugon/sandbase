# Roblox Badges API: pricing, parameters and code examples

`roblox/badges` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fbadges#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Which badges a Roblox game awards and how many players earned each, as a proxy for player progress and engagement.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fbadges#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fbadges#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/badges", "place_id": 920587237}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/badges', {'place_id': 920587237})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/badges", {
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
	result, err := c.Run(ctx, "roblox/badges", sandbase.Params{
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

Same call via the path form: `POST /v1/api/roblox/badges` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Experience link such as https://www.roblox.com/games/920587237/Adopt-Me. Pass exactly one of universe_id, place_id or url.  |
| `limit` | number |  | Badges per page; defaults to 25.  |
| `cursor` | string |  | next_cursor from the previous page.  |
| `place_id` | number |  | Place id, the number in roblox.com/games/<place id>/<name>.  |
| `universe_id` | number |  | Universe id, as returned by charts and search.  |

## Details

This API returns the list of badges configured for a Roblox experience along with award statistics such as all-time completions, daily completions, and win-rate rarity. Requests require exactly one identifier: a universe ID, a place ID, or an experience URL. Results can be paginated up to 100 badges per page.

### Use cases

- Analyze player progression milestones by tracking all-time completion counts across game achievements.
- Measure recent player activity and retention by monitoring badges awarded over the past 24 hours.
- Audit an experience's active badge catalog to verify which achievements are currently enabled.
- Compare difficulty curves across experiences by evaluating badge win-rate percentages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/badges" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": 920587237}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. |
| `limit` | number | No | Badges per page; defaults to 25. |
| `place_id` | number | No | Place id, the number in roblox.com/games/<place id>/<name>. |
| `universe_id` | number | No | Universe id, as returned by charts and search. |
| `url` | string | No | Experience link such as https://www.roblox.com/games/920587237/Adopt-Me. Pass exactly one of universe_id, place_id or url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "experience_name": "[🎄] Adopt Me!",
  "has_more": true,
  "next_cursor": "eyJrZXkiOiJpZF8ycXpCOGRWTnpVSFZET21GRHp3QUFBWThfcHMycHp3QUFxQ2FTbEFiVSIsInNvcnRPcmRlciI6IkFzYyIsInBhZ2luZ0RpcmVjdGlvbiI6IkZvcndhcmQiLCJwYWdlTnVtYmVyIjoyLCJka...",
  "observed_at_ms": 1798333080671,
  "records": [
    {
      "awarded_count": 1571114,
      "awarded_past_day": 111,
      "created": "2018-10-17T12:43:51.29+00:00",
      "description": "You managed to conquer the hardest obby in all of Adopt Me, very well done!",
      "enabled": true,
      "icon_image_id": 2494940857,
      "id": 2124439922,
      "name": "Tiny Isles",
      "updated": "2018-10-17T12:43:51.29+00:00",
      "url": "https://www.roblox.com/badges/2124439922",
      "win_rate_percent": 0
    }
  ],
  "universe_id": 383310974
}
```

### Response fields

| Field | Meaning |
|---|---|
| `experience_name` | The display name of the target Roblox experience. |
| `universe_id` | The unique numerical universe identifier for the experience. |
| `has_more` | Indicates whether additional pages of badge records are available. |
| `next_cursor` | The pagination token to supply in the cursor parameter for the subsequent page request. |
| `records[].id` | The unique numerical identifier for the badge. |
| `records[].name` | The display title of the badge. |
| `records[].enabled` | Whether the badge is currently active and can be earned by players. |
| `records[].awarded_count` | Total all-time number of times this badge has been awarded. |
| `records[].awarded_past_day` | The number of times players earned this badge in the preceding 24 hours. |
| `records[].win_rate_percent` | Roblox's calculated win-rate percentage indicating the badge's rarity. |

### Notes

- You must pass exactly one identifier per request: place_id, universe_id, or url.
- Page size is controlled by the limit parameter (defaults to 25, up to 100), and subsequent pages are fetched by passing next_cursor into cursor.
- To retrieve general metadata for an experience or its monetization passes, use [roblox/experience](/apis/roblox/experience) or [roblox/game-passes](/apis/roblox/game-passes).
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/badges.json`](../../../catalog/models/roblox/badges.json) · Store page: https://www.sandbase.ai/model/roblox/badges
