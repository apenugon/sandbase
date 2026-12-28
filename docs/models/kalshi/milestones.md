# Kalshi Event and Game Schedule API: pricing, parameters and code examples

`kalshi/milestones` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fmilestones#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List scheduled games, elections, earnings reports, and other milestones starting from a specific date. Filter results by category, competition, or event type.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fmilestones#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fmilestones#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/milestones"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/milestones', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/milestones", {});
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
	result, err := c.Run(ctx, "kalshi/milestones", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/milestones` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Keep one kind, such as football_game, basketball_game, hockey_match or political_race.  |
| `category` | string |  | Keep one category, as Kalshi writes it, such as Sports, Elections or Companies.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `start_date` | string |  | List from this day on, such as 2026-12-25 (UTC). Left out, it starts today.  |
| `competition` | string |  | Keep one competition, exactly as Kalshi writes it, such as NFL, NBA, EPL or La Liga.  |

## Details

This endpoint returns scheduled events on Kalshi in chronological order, such as sports matches, political races, and company earnings. Requests default to starting from the current date in UTC if no start date is supplied. Optional parameters filter by specific categories, competitions, or event types.

### Use cases

- Track upcoming sports matches linked to Kalshi prediction markets.
- Identify future political elections along with their associated event tickers.
- Obtain milestone identifiers needed to query live scores and play-by-play endpoints.
- Monitor corporate earnings release dates across upcoming calendar periods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/milestones" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Keep one category, as Kalshi writes it, such as Sports, Elections or Companies. |
| `competition` | string | No | Keep one competition, exactly as Kalshi writes it, such as NFL, NBA, EPL or La Liga. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `start_date` | string | No | List from this day on, such as 2026-12-25 (UTC). Left out, it starts today. |
| `type` | string | No | Keep one kind, such as football_game, basketball_game, hockey_match or political_race. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "milestones",
  "count": 20,
  "next_page_token": "pt1.shzmGhNwtPMsKhXDfCDAy_4Y3XboJfyP_Mb9e3odRlQ5_Qn1Qs5dIBzuoYk9b7JNJH8N1emfyWiMoany7hI4YIBHRHfRZEH702dfT6dkfjV-sz3hla12VporMzaK4vkEf-16C4AUEY7b7b1KzkNYkUubF...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kalshi",
  "results": [
    {
      "category": "Sports",
      "id": "15deb5b4-ec9d-5930-992f-48fbab0786db",
      "platform": "kalshi",
      "primary_event_tickers": [
        "KXNHLGAME-26DEC26NYIBOS"
      ],
      "rank": 1,
      "related_event_tickers": [
        "KXNHLGAME-26DEC26NYIBOS"
      ],
      "start_at": "2026-12-27T00:00:00+00:00",
      "title": "New York I at Boston",
      "type": "hockey_match"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque token string passed into subsequent requests to view the next page. |
| `pagination.has_more` | Indicates whether additional result pages remain. |
| `results[].id` | Unique identifier for the scheduled event or game. |
| `results[].title` | Descriptive title of the scheduled event. |
| `results[].category` | High-level classification for the event, such as Sports or Elections. |
| `results[].type` | Specific classification of the milestone, such as hockey_match or political_race. |
| `results[].start_at` | Scheduled start timestamp formatted in UTC with time zone offset. |
| `results[].primary_event_tickers[]` | Market ticker symbol tied directly to this scheduled event. |

### Notes

- Results return 20 items per page sorted in chronological order.
- Leaving out start_date defaults the schedule to start on today's date in UTC.
- To step through pagination, supply the returned next_page_token into page_token on the next call while keeping other parameters identical.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/milestones.json`](../../../catalog/models/kalshi/milestones.json) · Store page: https://www.sandbase.ai/model/kalshi/milestones
