# Weibo Recommended Live Rooms API: pricing, parameters and code examples

`weibo/live-rooms` · data API · Weibo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weibo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weibo%2Flive-rooms#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List active live broadcast rooms currently recommended by Weibo without providing any request parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Flive-rooms#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=weibo%2Flive-rooms#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weibo/live-rooms"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weibo/live-rooms', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("weibo/live-rooms", {});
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
	result, err := c.Run(ctx, "weibo/live-rooms", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/weibo/live-rooms` with the body above minus `model`.

## Details

This endpoint returns a curated list of active live broadcast rooms recommended by Weibo, ordered with newest streams first. Each record includes broadcaster identifiers, room IDs, and cover image URLs. No request parameters are required.

### Use cases

- Track featured live broadcasters on Weibo in real time.
- Collect live room identifiers to query stream links and view metrics from related endpoints.
- Display active Weibo video streams on external media dashboards.
- Monitor live broadcasting trends among recommended creators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weibo/live-rooms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "live_rooms",
  "count": 51,
  "platform": "weibo",
  "results": [
    {
      "author_id": "8378155345",
      "author_name": "下雨好无聊-",
      "author_username": "下雨好无聊-",
      "cover_image_url": "https://wx4.sinaimg.cn/large/0098ZSVPly8ik9sikm24tj30sg0sg0wv.jpg",
      "is_live": true,
      "live_room_id": "1022:2321325380870642208276",
      "platform": "weibo",
      "status": "live",
      "url": "https://weibo.com/l/wblive/p/show/1022:2321325380870642208276"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of live rooms returned in the response. |
| `results[].live_room_id` | Unique identifier for the broadcast room. |
| `results[].author_id` | Unique account identifier of the host. |
| `results[].author_name` | Display name of the host. |
| `results[].cover_image_url` | Direct URL to the live stream cover thumbnail. |
| `results[].is_live` | Boolean flag indicating if the room is currently broadcasting. |
| `results[].status` | Broadcast status text of the room. |
| `results[].url` | Direct web link to open the live room on Weibo. |

### Notes

- No query or body parameters are needed for this request.
- Returns approximately 50 curated live streams rather than a complete directory of all concurrent broadcasts.
- Returned live_room_id values can be used to query room details such as view counts and playback URLs.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weibo/live-rooms.json`](../../../catalog/models/weibo/live-rooms.json) · Store page: https://www.sandbase.ai/model/weibo/live-rooms
