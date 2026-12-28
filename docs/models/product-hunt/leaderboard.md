# Product Hunt Launch Leaderboards API: pricing, parameters and code examples

`product-hunt/leaderboard` · data API · Product Hunt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/product-hunt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=product-hunt%2Fleaderboard#inspect)

**Price:** $0.037188 per run in this example (actual price may vary) · **Modes:** sync

Get the top 50 Product Hunt launches for a specific week, month, or year. Accepts an optional date string and period type, defaulting to the current week.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.037188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.037188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Fleaderboard#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=product-hunt%2Fleaderboard#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "product-hunt/leaderboard"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('product-hunt/leaderboard', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("product-hunt/leaderboard", {});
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
	result, err := c.Run(ctx, "product-hunt/leaderboard", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/product-hunt/leaderboard` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string |  | Any day in the period you want, as YYYY-MM-DD; 2026-W51 also works for weekly, 2026-11 for monthly and 2026 for yearly. Leave it out for the current period. Leaderboards start in 2026: earlier dates return 422, and a…  |
| `period` | string |  | Which leaderboard: weekly (default), monthly or yearly.  |

## Details

This endpoint returns the top 50 ranked launches for a weekly, monthly, or yearly timeframe. You can select the leaderboard span with the period parameter and target a specific date or interval. If no date is supplied, the response provides the rankings for the ongoing period.

### Use cases

- Track winning software launches across recent weeks and months.
- Identify top-ranked tools in a given calendar year for competitive analysis.
- Monitor vote totals and comment counts recorded for historical leaderboard placements.
- Extract external website links and product URLs for notable new tech launches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/product-hunt/leaderboard" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `date` | string | No | Any day in the period you want, as YYYY-MM-DD; 2026-W51 also works for weekly, 2026-11 for monthly and 2026 for yearly. Leave it out for the current period. Leaderboards start in 2026: earlier dates return 422, and a period that has not started returns an empty result. |
| `period` | string | No | Which leaderboard: weekly (default), monthly or yearly. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "leaderboard",
  "count": 50,
  "platform": "producthunt",
  "results": [
    {
      "comment_count": 100,
      "id": "1351325",
      "image_url": "https://ph-files.imgix.net/d869e36b-0fc6-4fa7-8f2e-49ab67d506ad.png?auto=format",
      "name": "Shop Honestly",
      "period": "weekly",
      "period_label": "Week 52, 2026 — Dec 21 to Dec 27",
      "platform": "producthunt",
      "posted_at": "2026-12-22T00:00:01+00:00",
      "rank": 1,
      "slug": "honestly",
      "synced_at": "2026-12-27T00:00:03+00:00",
      "tagline": "Honest reviews from social media, right where you shop",
      "url": "https://www.producthunt.com/products/honestly",
      "vote_count": 322,
      "website": "https://www.producthunt.com/r/D2SAZPHU7GOBYJ"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].rank` | Position of the launch on the Product Hunt leaderboard for the specified period. |
| `results[].name` | Display name of the launched product. |
| `results[].tagline` | Short descriptive summary or slogan of the product. |
| `results[].vote_count` | Number of upvotes recorded at the sync time. |
| `results[].comment_count` | Number of discussion comments recorded at the sync time. |
| `results[].posted_at` | Timestamp indicating when the launch went live. |
| `results[].synced_at` | Timestamp when leaderboard ranks and metrics were recorded. |
| `results[].url` | URL to the product profile on Product Hunt. |
| `results[].website` | External destination link associated with the product. |

### Notes

- Leaderboard records start in 2026; dates prior to 2026 return a 422 status code.
- Periods that have not started yet return an empty results array.
- Date inputs accept YYYY-MM-DD, week strings like 2026-W51, month strings like 2026-11, or year strings like 2026.
- Vote counts and comment counts reflect snapshots from synced_at and might differ from real-time totals.

### Pricing

$0.037188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/product-hunt/leaderboard.json`](../../../catalog/models/product-hunt/leaderboard.json) · Store page: https://www.sandbase.ai/model/product-hunt/leaderboard
