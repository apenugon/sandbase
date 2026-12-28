# Kalshi Trader Profiles API: pricing, parameters and code examples

`kalshi/trader-profile` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Ftrader-profile#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get public profile information, social metrics, and trading activity for a specific Kalshi user by their username or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Ftrader-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Ftrader-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/trader-profile", "username": "imawhale"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/trader-profile', {'username': 'imawhale'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/trader-profile", {
  "username": "imawhale"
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
	result, err := c.Run(ctx, "kalshi/trader-profile", sandbase.Params{
		"username": "imawhale",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/trader-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The trader's name on Kalshi, the username on leaderboard rows, or a profile link.  |

## Details

This endpoint returns public profile data for an individual trader on Kalshi. It accepts a username, leaderboard handle, or profile URL as the primary input parameter. The returned data includes user identifiers, follower counts, view metrics, and total contract volume.

### Use cases

- Inspect top traders found on Kalshi leaderboards to evaluate their trading activity and audience reach.
- Display community profiles with bio links, join dates, and follower counts inside prediction market dashboards.
- Track changes in a trader's contract volume and view count over time.
- Verify a trader's unique account identifier and account metadata before displaying their public stats.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/trader-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "imawhale"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The trader's name on Kalshi, the username on leaderboard rows, or a profile link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trader_profile",
  "platform": "kalshi",
  "results": {
    "bio": "www.imawhale.com",
    "follower_count": 88702,
    "following_count": 1,
    "id": "64d2a8bd-d25c-2366-558f-9794e6376a9a",
    "joined_at": "2025-09-07T00:00:00+00:00",
    "platform": "kalshi",
    "post_count": 0,
    "top_categories": [],
    "username": "imawhale",
    "view_count": 3094517,
    "volume": 3338837673
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique identifier assigned to the trader account. |
| `results.username` | Public username of the trader on Kalshi. |
| `results.bio` | Public biography text or link set by the user. |
| `results.follower_count` | Total number of users following this trader. |
| `results.following_count` | Total number of accounts this trader follows. |
| `results.joined_at` | Timestamp indicating when the trader registered their account. |
| `results.view_count` | Total number of times the trader's profile has been viewed. |
| `results.volume` | Total number of contracts traded across the account lifetime. |

### Notes

- Accepts a plain username, a leaderboard row handle, or a full profile URL as the input value.
- The volume field counts the number of contracts rather than total currency value.
- Optional metrics such as dollar volume, profit, and market count appear only when the trader makes them visible on their profile.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/trader-profile.json`](../../../catalog/models/kalshi/trader-profile.json) · Store page: https://www.sandbase.ai/model/kalshi/trader-profile
