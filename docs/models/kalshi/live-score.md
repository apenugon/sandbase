# Kalshi Live Game Score API: pricing, parameters and code examples

`kalshi/live-score` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Flive-score#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get the current or final score and game status for an athletic event using a milestone identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Flive-score#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Flive-score#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/live-score", "milestone_id": "4fdc6cf5-addc-4ff7-8645-c5b3347543aa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/live-score', {'milestone_id': '4fdc6cf5-addc-4ff7-8645-c5b3347543aa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/live-score", {
  "milestone_id": "4fdc6cf5-addc-4ff7-8645-c5b3347543aa"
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
	result, err := c.Run(ctx, "kalshi/live-score", sandbase.Params{
		"milestone_id": "4fdc6cf5-addc-4ff7-8645-c5b3347543aa",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/live-score` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `milestone_id` | string | yes | The milestone's ID, the id on milestones rows.  |

## Details

This endpoint returns current and final scoring data, clock status, and event progression for a specified match. It requires the unique milestone identifier linked to the target game. If an event milestone lacks scoring data, the response returns empty.

### Use cases

- Display real-time match scores and remaining time in a sports dashboard.
- Track event completion and winning outcomes to verify prediction market resolutions.
- Monitor live play descriptions and official review statuses during games.
- Archive historical match outcomes and final scores for completed sporting events.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/live-score" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"milestone_id": "4fdc6cf5-addc-4ff7-8645-c5b3347543aa"}'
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
  "action": "live_score",
  "platform": "kalshi",
  "results": {
    "away_score": 23,
    "clock": "00:00",
    "details": {
      "away_points": 23,
      "home_points": 20,
      "is_under_review": false,
      "pending_try": false,
      "result_pending": false
    },
    "home_score": 20,
    "last_play": "68 yard field goal attempt by Justin Tucker is NO GOOD. Holder: M.Araiza.",
    "milestone_id": "4fdc6cf5-addc-4ff7-8645-c5b3347543aa",
    "period": 4,
    "platform": "kalshi",
    "status": "closed",
    "type": "football_game",
    "updated_at": "2026-12-22T05:05:15+00:00",
    "winner": "d1d64188-5cd5-4feb-97ff-8542c9dbeb43"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.away_score` | Points or goals accumulated by the away team. |
| `results.home_score` | Points or goals accumulated by the home team. |
| `results.clock` | Remaining match time in the active period. |
| `results.period` | Current quarter, half, or session number of the match. |
| `results.status` | State of the match, such as closed or in progress. |
| `results.last_play` | Text description of the most recent on-field action. |
| `results.winner` | Identifier of the winning participant once the game concludes. |
| `results.details.is_under_review` | Indicates whether the previous action is under official referee review. |

### Notes

- The milestone_id parameter requires a valid UUID string.
- Milestones without score information yield an empty result object.
- Fields inside the details object change based on the specific sport.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/live-score.json`](../../../catalog/models/kalshi/live-score.json) · Store page: https://www.sandbase.ai/model/kalshi/live-score
