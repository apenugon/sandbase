# Bilibili Creator Representative Videos API: pricing, parameters and code examples

`bilibili/huahuo/upper-representative` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/bilibili.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fhuahuo%2Fupper-representative#inspect)

**Price:** $0.006 per call · **Modes:** sync

List representative personal or commercial showcase videos for a specified Bilibili creator using their member ID.

## Pricing

- **$0.006 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-representative#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fhuahuo%2Fupper-representative#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/huahuo/upper-representative", "upper_mid": 359844033}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/huahuo/upper-representative', {'upper_mid': 359844033})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/huahuo/upper-representative", {
  "upper_mid": 359844033
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "bilibili/huahuo/upper-representative", sandbase.Params{
		"upper_mid": 359844033,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/huahuo/upper-representative` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | integer |  | Type.  |
| `upper_mid` | integer | yes | Upper mid.  |

## Details

This endpoint delivers a list of showcase videos for a given Bilibili creator ID, covering either personal projects or brand collaborations. It supplies engagement counts, interaction rates, milestone badges, and media metadata. Requests require the numerical account ID and accept an optional flag to filter by video category.

### Use cases

- Evaluate an influencer's past commercial video performance before booking sponsorships.
- Benchmark audience interaction rates across an uploader's best-performing content.
- Audit portfolio media to identify popular genres and formats for a given channel.
- Track view milestone badges and engagement statistics for creator talent discovery.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/huahuo/upper-representative" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upper_mid": 359844033}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upper_mid` | integer | Yes | Upper mid. |
| `type` | integer | No | Type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "archive_highlights_vo": {
      "is_high_interact": 1,
      "is_hot": 1,
      "is_popular": 1,
      "likes": "十万点赞",
      "play": "百万播放",
      "ranking": 0
    },
    "authorize_brand_name": null,
    "av_id": 117216754470608,
    "bv_id": "BV13Rty6pEeB",
    "category_names": [
      "游戏"
    ],
    "comment_cnt": 3337,
    "cooperation_type": 1,
    "cover": "http://i2.hdslb.com/bfs/archive/64acf77193875d8af5a4f7c7876cd9c0f560c31a.jpg",
    "danmu_cnt": 3080,
    "duration": 441,
    "id": null,
    "interact_cnt": 387611,
    "interact_rate": 21.2,
    "is_binded": null,
    "like_cnt": 248632,
    "play_cnt": 1828086,
    "pub_time": 1788600825,
    "state": 0,
    "tag": null,
    "title": "【4k超清】《乾乾特工·西部篇》牛仔回归……",
    "type": 2,
    "type_desc": "商业稿件",
    "upper_mid": 359844033,
    "vt": 0
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].bv_id` | The unique alphanumeric identifier for the video. |
| `[].title` | Title of the video. |
| `[].play_cnt` | Total view count accumulated by the video. |
| `[].like_cnt` | Total number of likes received by the video. |
| `[].interact_rate` | Audience interaction rate expressed as a percentage. |
| `[].duration` | Total length of the video in seconds. |
| `[].type_desc` | Text label classifying the video category, such as commercial work. |
| `[].archive_highlights_vo.play` | Milestone achievement label describing total view volume. |

### Notes

- The upper_mid parameter requires the creator's numerical user ID.
- The type parameter accepts 1 for personal showcase works and 2 for commercial works, defaulting to 2.
- The response directly returns a JSON array of video objects, or an empty array if none are listed.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/huahuo/upper-representative.json`](../../../../catalog/models/bilibili/huahuo/upper-representative.json) · Store page: https://www.sandbase.ai/model/bilibili/huahuo/upper-representative
