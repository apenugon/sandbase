# Douyu Room Details API: pricing, parameters and code examples

`douyu/room-detail` · data API · Douyu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douyu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyu%2Froom-detail#inspect)

**Price:** $0.001249 per run in this example (actual price may vary) · **Modes:** sync

Get live stream information for a specific Douyu channel using a room ID or room link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001249 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001249)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyu%2Froom-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyu%2Froom-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyu/room-detail", "room_id": "5526219"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyu/room-detail', {'room_id': '5526219'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyu/room-detail", {
  "room_id": "5526219"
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
	result, err := c.Run(ctx, "douyu/room-detail", sandbase.Params{
		"room_id": "5526219",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyu/room-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `room_id` | string | yes | Room number, such as 5526219, or the room's douyu.com link.  |

## Details

This endpoint returns broadcast details for a Douyu channel, including live status, start time, stream title, streamer identity, and room heat metrics. It requires either a numeric room ID or a full room URL as input. The data allows client applications to monitor channel activity in real time.

### Use cases

- Check whether a specific streamer is currently broadcasting live.
- Track stream popularity metrics like heat score and viewer count over time.
- Collect stream titles and game categories for platform content analysis.
- Display channel preview images and streamer avatar links on an external dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyu/room-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"room_id": "5526219"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `room_id` | string | Yes | Room number, such as 5526219, or the room's douyu.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "room_detail",
  "platform": "douyu",
  "results": {
    "avatar_url": "https://apic.douyucdn.cn/upload/avatar_v3/202009/12e21540f2a342108c9aeb7a67ae11c6_big.jpg",
    "category": "英雄联盟",
    "category_id": "1",
    "heat_score": 2551928,
    "image_url": "https://rpic.douyucdn.cn/asrpic/261227/5526219_src_1634.avif/dy1",
    "is_live": true,
    "live_started_at": "2026-12-27T11:59:59+08:00",
    "platform": "douyu",
    "room_id": "5526219",
    "streamer_name": "南波儿大魔王丶",
    "title": "海斗人头奖金挑战赛！",
    "url": "https://www.douyu.com/5526219",
    "viewer_count": 2551928
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.room_id` | Unique numeric identifier of the Douyu room. |
| `results.is_live` | Indicates whether the channel is actively streaming at the time of the query. |
| `results.live_started_at` | Timestamp indicating when the current live broadcast began. |
| `results.streamer_name` | Username of the streamer hosting the channel. |
| `results.title` | Current title set for the room broadcast. |
| `results.category` | Name of the game or content category assigned to the stream. |
| `results.heat_score` | Current popularity score generated by the platform. |
| `results.viewer_count` | Estimated count of active viewers in the room. |
| `results.image_url` | URL to the current snapshot or cover image of the broadcast. |

### Notes

- The room_id parameter accepts either a raw numeric identifier or a complete douyu.com room URL.
- The live_started_at timestamp includes a time zone offset.
- Popularity and viewer statistics reflect platform values at the exact moment of the query.

### Pricing

$0.001249 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douyu/room-detail.json`](../../../catalog/models/douyu/room-detail.json) · Store page: https://www.sandbase.ai/model/douyu/room-detail
