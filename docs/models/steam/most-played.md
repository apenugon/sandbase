# Steam Most Played API: pricing, parameters and code examples

`steam/most-played` · data API · Steam · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/steam.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=steam%2Fmost-played#inspect)

**Price:** about $0.01 per call · **Modes:** sync

What is being played right now.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=steam%2Fmost-played#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=steam%2Fmost-played#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steam/most-played", "limit": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('steam/most-played', {'limit': 10})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("steam/most-played", {
  "limit": 10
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
	result, err := c.Run(ctx, "steam/most-played", sandbase.Params{
		"limit": 10,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/steam/most-played` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Ranks to return, 1 to 100. Default 100.  |
| `language` | string |  | Steam language name for localized text, e.g. english, german, french. Default english. Pattern: ^[a-z]{2,20}$.  |

## Details

This API returns the top games on Steam ranked by active concurrent players, including each title's daily peak player count. It accepts an optional rank limit up to 100 and a language name for localized game titles. The response returns a single list ordered from the highest player count downward.

### Use cases

- Displaying real-time leaderboards of the most-played titles on Steam.
- Tracking daily peak player volumes across top PC games.
- Comparing active player counts between free-to-play and premium games.
- Monitoring sudden surges in active player counts for trending titles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/steam/most-played" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"limit": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | Steam language name for localized text, e.g. english, german, french. Default english. Pattern: ^[a-z]{2,20}$. |
| `limit` | number | No | Ranks to return, 1 to 100. Default 100. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "items": [
    {
      "appid": 730,
      "concurrent_in_game": 676684,
      "developers": [
        "Valve"
      ],
      "is_free": true,
      "name": "Counter-Strike 2",
      "peak_in_game": 1366514,
      "publishers": [
        "Valve"
      ],
      "rank": 1,
      "store_url": "https://store.steampowered.com/app/730/"
    }
  ],
  "last_update": 1798332995,
  "observed_at_ms": 1798333183904
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of game items returned in the current response. |
| `items[].rank` | Current leaderboard position based on concurrent players, starting at 1. |
| `items[].appid` | Unique Steam application ID. |
| `items[].name` | Title of the game, localized to the requested language. |
| `items[].concurrent_in_game` | Number of players actively playing the game at the time of observation. |
| `items[].peak_in_game` | Highest concurrent player count recorded for the game within the current day. |
| `items[].is_free` | Boolean indicating if the game is free to play. |
| `items[].store_url` | Direct URL to the title's Steam store page. |
| `last_update` | Unix timestamp in seconds indicating when Steam last updated the chart metrics. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when this response was observed. |

### Notes

- The `limit` parameter accepts integers from 1 to 100 and defaults to 100; there is no offset or pagination beyond the top 100 ranks.
- The `language` parameter accepts full lowercase language names (such as english, french, or german) matching the pattern ^[a-z]{2,20}$.
- To check real-time player counts for games outside the top 100, use [steam/current-players](/apis/steam/current-players).
- Data comes from Steam and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/steam/most-played.json`](../../../catalog/models/steam/most-played.json) · Store page: https://www.sandbase.ai/model/steam/most-played
