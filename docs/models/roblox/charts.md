# Roblox Charts API: pricing, parameters and code examples

`roblox/charts` · data API · Roblox · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/roblox.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=roblox%2Fcharts#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Which Roblox games are the most played, trending, top earning or top rated right now, with live player counts, overall or for one country or device.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fcharts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=roblox%2Fcharts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/charts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('roblox/charts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("roblox/charts", {});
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
	result, err := c.Run(ctx, "roblox/charts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/roblox/charts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `chart` | string |  | Which chart; defaults to top-playing-now (sorted by concurrent players).  |
| `limit` | number |  | Experiences to return; defaults to 50.  |
| `device` | string |  | Device filter; defaults to all.  |
| `country` | string |  | Two-letter country code (us, br, ph) or all; defaults to all.  |

## Details

This API returns real-time Roblox chart rankings such as Top Playing Now, Top Trending, and Top Earning. It accepts optional filters for chart type, country, device platform, and the maximum number of experiences to retrieve. Each entry provides rank, identifiers, live concurrent player count, ratings, and genre metadata.

### Use cases

- Monitor which Roblox games have the highest concurrent player counts globally or by country.
- Track breakout games appearing on the Top Trending or Up-and-Coming charts.
- Analyze genre distribution and maturity ratings among the top-earning experiences.
- Identify platform-specific gameplay trends by filtering charts by device type.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/roblox/charts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `chart` | string | No | Which chart; defaults to top-playing-now (sorted by concurrent players). |
| `country` | string | No | Two-letter country code (us, br, ph) or all; defaults to all. |
| `device` | string | No | Device filter; defaults to all. |
| `limit` | number | No | Experiences to return; defaults to 50. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "chart": "top-playing-now",
  "chart_name": "Top Playing Now",
  "country": "all",
  "description": "Top experiences sorted by the number of concurrent users.",
  "device": "all",
  "observed_at_ms": 1798333079659,
  "records": [
    {
      "content_maturity": "minimal",
      "down_votes": 20575,
      "genre": "RPG",
      "is_sponsored": false,
      "like_ratio": 92.7,
      "name": "Anime Pixel Legends",
      "playing": 1193270,
      "rank": 1,
      "root_place_id": 127888232241302,
      "universe_id": 10774764208,
      "up_votes": 262412,
      "url": "https://www.roblox.com/games/127888232241302"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `chart` | Identifier slug of the returned chart, such as top-playing-now. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the chart data was recorded. |
| `records[].rank` | Numerical rank of the experience within the specified chart, starting at 1. |
| `records[].name` | Display title of the Roblox experience. |
| `records[].universe_id` | Unique numeric identifier for the experience's universe. |
| `records[].root_place_id` | Numeric ID of the primary starting place within the experience. |
| `records[].playing` | Current number of concurrent active players in the experience. |
| `records[].like_ratio` | Percentage of positive player votes, represented as a float from 0 to 100. |
| `records[].genre` | Assigned gameplay genre category, such as RPG or Simulation. |
| `records[].content_maturity` | Content maturity rating assigned to the experience, such as minimal or mild. |

### Notes

- Country filters accept a two-letter lowercase code (e.g., 'us', 'br') or 'all'.
- The 'limit' parameter defaults to 50 items and can return up to 100 entries depending on chart availability.
- Use the 'universe_id' field with [roblox/experience](/apis/roblox/experience) to look up detailed metadata for an individual game.
- Data comes from Roblox and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/roblox/charts.json`](../../../catalog/models/roblox/charts.json) · Store page: https://www.sandbase.ai/model/roblox/charts
