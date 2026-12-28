# Kalshi Game Play-by-Play API: pricing, parameters and code examples

`kalshi/play-by-play` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fplay-by-play#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get chronological play-by-play events and period scores for a specific sports game. Requires a milestone ID identifying the game.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fplay-by-play#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fplay-by-play#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/play-by-play", "milestone_id": "b84cac8b-978e-5bc8-a869-9459dcbc6f5d"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/play-by-play', {'milestone_id': 'b84cac8b-978e-5bc8-a869-9459dcbc6f5d'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/play-by-play", {
  "milestone_id": "b84cac8b-978e-5bc8-a869-9459dcbc6f5d"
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
	result, err := c.Run(ctx, "kalshi/play-by-play", sandbase.Params{
		"milestone_id": "b84cac8b-978e-5bc8-a869-9459dcbc6f5d",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/play-by-play` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `milestone_id` | string | yes | The milestone's ID, the id on milestones rows.  |

## Details

This endpoint returns the complete sequence of plays, clock times, and scores organized by period for a single game. It supports football, basketball, hockey, soccer, and cricket events. Queries require a milestone ID corresponding to the target game.

### Use cases

- Reconstruct the chronological timeline of scoring actions and clock stoppages across match periods.
- Track specific player events such as shots on goal, hits, or faceoffs during a contest.
- Verify exact event sequence numbers and final period scores against market resolution criteria.
- Display real-time or post-game drive and possession summaries in analytical dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/play-by-play" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"milestone_id": "b84cac8b-978e-5bc8-a869-9459dcbc6f5d"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `milestone_id` | string | Yes | The milestone's ID, the id on milestones rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "play_by_play",
  "platform": "kalshi",
  "results": {
    "milestone_id": "b84cac8b-978e-5bc8-a869-9459dcbc6f5d",
    "period_count": 3,
    "periods": [
      {
        "away_score": 7,
        "away_team_id": "999aeed3-b537-4775-a2f1-bfcfb9916303",
        "events": [
          {
            "away_points": 7,
            "clock": "00:00",
            "description": "End of Game",
            "home_points": 5,
            "sequence": 338
          }
        ],
        "home_score": 5,
        "home_team_id": "49b28762-c1b6-4962-a0cb-f1578510cad8",
        "period_name": "3rd Period",
        "period_number": 3,
        "period_type": "period"
      }
    ],
    "platform": "kalshi",
    "play_count": 338
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.milestone_id` | Unique identifier for the sports milestone. |
| `results.period_count` | Total count of periods recorded for the match. |
| `results.play_count` | Total count of recorded event sequences across the game. |
| `results.periods[].period_name` | Display label for the match segment, such as 1st Period or 2nd Period. |
| `results.periods[].home_score` | Total points accumulated by the home team by the end of the period. |
| `results.periods[].away_score` | Total points accumulated by the away team by the end of the period. |
| `results.periods[].events[].sequence` | Chronological order number of the play event. |
| `results.periods[].events[].clock` | Time remaining on the game clock when the event occurred. |
| `results.periods[].events[].description` | Text explanation of the play or game action. |
| `results.periods[].events[].shot_on_goal.shooter_name` | Full name of the athlete who took the shot, when present. |

### Notes

- Requires a valid milestone_id string matching an existing game record.
- Coverage is restricted to football, basketball, hockey, soccer, and cricket.
- Games lacking event records or events from other sports return an empty result.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/play-by-play.json`](../../../catalog/models/kalshi/play-by-play.json) · Store page: https://www.sandbase.ai/model/kalshi/play-by-play
