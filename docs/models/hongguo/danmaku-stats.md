# Hongguo Short Drama Episode Bullet Comment Stats API: pricing, parameters and code examples

`hongguo/danmaku-stats` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fdanmaku-stats#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Get bullet-comment counts, 30-second timeline distributions, and durations for a Hongguo short drama episode using a series ID or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fdanmaku-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fdanmaku-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/danmaku-stats", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/danmaku-stats', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/danmaku-stats", {
  "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"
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
	result, err := c.Run(ctx, "hongguo/danmaku-stats", sandbase.Params{
		"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/danmaku-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |
| `episode` | integer |  | Which episode, 1 to 5; episode 1 when left out. The Hongguo website publishes only the first 5 episodes of each series, so later ones are not available; other values are rejected.  |

## Details

This endpoint returns total bullet comments, a 30-second timeline distribution, and duration for a Hongguo short drama episode. It requires a series identifier or link and an optional episode number from 1 to 5. When the platform provides no bullet-comment total for the episode, the endpoint returns an empty result object.

### Use cases

- Track viewer interaction spikes across 30-second intervals of an episode.
- Compare overall bullet-comment volume across the first five episodes of a series.
- Measure comment density relative to total episode duration.
- Identify high-engagement scenes within individual short drama episodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/danmaku-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or https://hongguoduanju.com/player/7713932101447322649, or a share link from the app such as https://novelquickapp.com/s/<code>/, alone or inside the full share text. Other forms are rejected. |
| `episode` | integer | No | Which episode, 1 to 5; episode 1 when left out. The Hongguo website publishes only the first 5 episodes of each series, so later ones are not available; other values are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "danmaku_stats",
  "empty_reason": {
    "code": "no_danmaku_count",
    "message": "This episode exists, but Hongguo gives no bullet-comment total for it, so nothing is returned. The bullet comments themselves are on hongguo/danmaku. The cal..."
  },
  "platform": "hongguo",
  "refund": {
    "credits": 115,
    "status": "succeeded"
  },
  "results": {}
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The operation executed for the request. |
| `empty_reason` | An object detailing why no episode statistics were returned. |
| `empty_reason.code` | A machine-readable status code explaining the empty result. |
| `empty_reason.message` | A text message explaining why bullet-comment data is missing. |
| `platform` | The media platform name associated with the series. |
| `refund.credits` | The number of account credits returned when no metrics exist. |
| `refund.status` | The completion state of the credit return process. |
| `results` | The container for episode metrics, which is empty when totals are unavailable. |

### Notes

- The url parameter accepts a numeric series ID, a web player or detail URL, or an app share URL.
- The episode parameter accepts integers from 1 to 5, defaulting to 1; episodes beyond 5 are not hosted on the website and are rejected.
- If Hongguo does not report a bullet-comment total for an episode, results remains empty and credits are refunded.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/danmaku-stats.json`](../../../catalog/models/hongguo/danmaku-stats.json) · Store page: https://www.sandbase.ai/model/hongguo/danmaku-stats
