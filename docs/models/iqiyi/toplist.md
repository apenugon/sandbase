# iQIYI Popularity Rankings API: pricing, parameters and code examples

`iqiyi/toplist` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Ftoplist#inspect)

**Price:** $0.054 per run in this example (actual price may vary) · **Modes:** sync

List ranked video titles from the iQIYI live popularity chart based on category and row count.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.054 |
| limit=50 | 0.054 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.054 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Ftoplist#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Ftoplist#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/toplist"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/toplist', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/toplist", {});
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
	result, err := c.Run(ctx, "iqiyi/toplist", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/toplist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. default `50`; range 1–50 |
| `category` | string |  | all (default) for the overall chart, or movie, tv_series, documentary, animation, variety_shows or kids.  |

## Details

This endpoint returns real-time popularity rankings for video content on iQIYI, including title metadata, rank positions, and heat scores. Users can filter by content categories such as movies or TV series and specify a row limit up to 50.

### Use cases

- Track trending Chinese drama and variety show rankings over time.
- Compare popularity scores across different media categories on iQIYI.
- Populate external entertainment dashboards with current top-charting streaming titles.
- Analyze audience engagement metrics such as danmaku and discussion activity for leading programs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/toplist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | all (default) for the overall chart, or movie, tv_series, documentary, animation, variety_shows or kids. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "toplist",
  "count": 25,
  "platform": "iqiyi",
  "results": [
    {
      "album_id": "2832146796149801",
      "danmaku_text": "超100万条弹幕",
      "description": "冷静理智的检察官徐如林在一次庭审中重逢了昔日徒弟罗迅，已经身为律师的罗迅与师父针锋相对，成了一对知己知彼的敌手。三年前因一桩旧案，罗迅离开检察院。她再次归来带着一个清晰的目标：打败徐如林。而徐如林坦然接招，二人屡屡交手。随着再遇与对垒，罗迅逐渐意识到徐如林的良苦用心，二人对峙的尖刺被软化，误会逐渐消融。徐如林看到...",
      "discussion_text": "超50万讨论",
      "heat_count": 8614,
      "highlight": "辩非胜负 诉为人心",
      "id": "5075002510159700",
      "image_url": "https://pic6.iqiyipic.com/image/20261214/c3/5f/a_100598193_m_601_m7.jpg",
      "platform": "iqiyi",
      "rank": 1,
      "tags_text": "电视剧 / 2026 / 罪案 犯罪 / 王阳 孙千",
      "title": "心诉",
      "url": "https://www.iqiyi.com/v_1f4nyu05vso.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of titles returned in the response. |
| `results[].rank` | Numerical position of the title on the popularity chart. |
| `results[].title` | Name of the video or series. |
| `results[].heat_count` | Platform engagement index score representing popularity rather than raw views. |
| `results[].album_id` | Identifier for the video album. |
| `results[].danmaku_text` | Text summary of viewer on-screen comment volume. |
| `results[].discussion_text` | Text summary of user comment and discussion counts. |
| `results[].tags_text` | Category tags covering media type, release year, genres, and cast members. |
| `results[].url` | Direct web address to the video page on iQIYI. |

### Notes

- The category parameter accepts all, movie, tv_series, documentary, animation, variety_shows, or kids.
- The limit parameter accepts integer values from 1 to 50 and defaults to 50.
- The heat_count value reflects an internal platform score rather than unique view numbers.

### Pricing

$0.054 per block of 50 rows: the default 50 rows cost $0.054, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/toplist.json`](../../../catalog/models/iqiyi/toplist.json) · Store page: https://www.sandbase.ai/model/iqiyi/toplist
