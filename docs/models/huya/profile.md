# Huya Streamer Profile API: pricing, parameters and code examples

`huya/profile` · data API · Huya · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/huya.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=huya%2Fprofile#inspect)

**Price:** $0.001249 per run in this example (actual price may vary) · **Modes:** sync

Look up profile information and live streaming status for a Huya streamer using their room ID or room link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=huya%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=huya%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "huya/profile", "room_id": "660000"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('huya/profile', {'room_id': '660000'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("huya/profile", {
  "room_id": "660000"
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
	result, err := c.Run(ctx, "huya/profile", sandbase.Params{
		"room_id": "660000",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/huya/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `room_id` | string | yes | Room number, such as 660000, or the room's huya.com link with the number in it.  |

## Details

This endpoint returns channel metadata and active broadcast information for a Huya creator, including follower counts, category, and heat scores. It accepts either a numeric room identifier or a full Huya room URL. When a streamer is on air, the response includes the broadcast title and start timestamp.

### Use cases

- Monitor whether a specific streamer is currently broadcasting live.
- Track follower numbers and room heat scores over time for creator analytics.
- Display channel metadata, categories, and avatars on community dashboards.
- Record stream start times and broadcast titles for session logging.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/huya/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"room_id": "660000"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `room_id` | string | Yes | Room number, such as 660000, or the room's huya.com link with the number in it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "huya",
  "results": {
    "avatar_url": "https://huyaimg.msstatic.com/avatar/1042/6f/3626ef611e990cbbcefab8e1bbc561_180_135.jpg?1797685634",
    "category": "英雄联盟",
    "follower_count": 17942294,
    "heat_score": 1480819,
    "is_live": true,
    "live_started_at": "2026-10-27T09:07:16+00:00",
    "live_title": "17点 OP vs 7H 传奇杯S4瑞士轮",
    "name": "虎牙英雄联盟赛事",
    "platform": "huya",
    "play_count_text": "198千万",
    "room_id": "660000",
    "url": "https://www.huya.com/660000",
    "user_id": "1346609715",
    "video_count_text": "1.6万",
    "yy_id": "1486578378"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.name` | Display name of the streamer or channel. |
| `results.room_id` | Numeric identifier of the streaming room. |
| `results.is_live` | Boolean indicator showing if the channel is currently streaming. |
| `results.follower_count` | Total number of users following the channel. |
| `results.heat_score` | Current platform popularity and engagement score for the room. |
| `results.category` | Current game or topic category assigned to the room. |
| `results.live_title` | Title of the active or most recent broadcast session. |
| `results.live_started_at` | ISO 8601 timestamp indicating when the ongoing broadcast started. |

### Notes

- The room_id parameter accepts either raw numeric strings or full huya.com room URLs.
- Broadcast fields such as live_started_at and live_title reflect the current stream when is_live is true.
- Each request inspects a single streamer room without pagination.

### Pricing

$0.001249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/huya/profile.json`](../../../catalog/models/huya/profile.json) · Store page: https://www.sandbase.ai/model/huya/profile
