# Bilibili Must-See Classic Videos API: pricing, parameters and code examples

`bilibili/popular-precious` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fpopular-precious#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Retrieve the curated list of Bilibili must-see classic videos along with viewer engagement metrics and author information without requiring parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fpopular-precious#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fpopular-precious#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/popular-precious"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/popular-precious', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/popular-precious", {});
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
	result, err := c.Run(ctx, "bilibili/popular-precious", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/popular-precious` with the body above minus `model`.

## Details

This endpoint returns Bilibili's curated must-see classic videos, including interaction statistics such as view counts, likes, coins, and shares. Each entry details author metadata, video duration, category classification, and editorial recommendation notes. It requires no request parameters.

### Use cases

- Track historical high-engagement videos on Bilibili for platform content analysis.
- Identify top-performing creators featured in Bilibili's official curated lists.
- Benchmark standard video engagement ratios across views, likes, and favorites.
- Populate discovery feeds with recognized classic content from the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/popular-precious" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "popular_precious",
  "count": 98,
  "platform": "bilibili",
  "results": [
    {
      "aid": "898762590",
      "author_avatar_url": "https://i2.hdslb.com/bfs/face/0e922aee61f819b3945d1ec5e6a1397b469864d2.jpg",
      "author_id": "170948267",
      "author_name": "衣戈猜想",
      "author_url": "https://space.bilibili.com/170948267",
      "category": "农村生活",
      "category_id": "2166",
      "cid": "783037295",
      "coin_count": 7540691,
      "comment_count": 69484,
      "danmaku_count": 317139,
      "duration_sec": 688,
      "duration_seconds": 688,
      "duration_text": "11:28",
      "favorite_count": 2649852,
      "id": "BV1MN4y177PB",
      "ip_location": "北京",
      "is_original": true,
      "like_count": 6426570,
      "list_description": "我不允许还有人没看过这98个宝藏视频！",
      "list_title": "入站必刷",
      "part_count": 1,
      "platform": "bilibili",
      "posted_at": "2022-07-25T00:00:00+00:00",
      "recommend_reason": "全网刷屏！治愈千万人的精神内耗",
      "share_count": 2539235,
      "thumbnail_url": "https://i2.hdslb.com/bfs/archive/349d11af2161fd4d734540df5206c66242b5e975.jpg",
      "title": "回村三天，二舅治好了我的精神内耗",
      "url": "https://www.bilibili.com/video/BV1MN4y177PB",
      "view_count": 59278308
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of classic videos included in the curated list. |
| `results[].id` | The unique Bilibili video identifier (BV ID). |
| `results[].title` | The title of the video. |
| `results[].author_name` | The display name of the content creator. |
| `results[].view_count` | The total number of views accumulated by the video. |
| `results[].like_count` | The total number of user likes on the video. |
| `results[].coin_count` | The total number of platform coins awarded to the video. |
| `results[].danmaku_count` | The total number of timed bullet comments overlaid on the video. |
| `results[].recommend_reason` | The editorial reason explaining why the video is featured. |

### Notes

- No request parameters are accepted or required.
- The response returns the entire collection within a single list under the results array.
- Engagement statistics reflect cumulative platform counts at the time of retrieval.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/popular-precious.json`](../../../catalog/models/bilibili/popular-precious.json) · Store page: https://www.sandbase.ai/model/bilibili/popular-precious
