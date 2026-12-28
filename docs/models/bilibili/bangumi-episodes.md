# Bilibili Season Episodes API: pricing, parameters and code examples

`bilibili/bangumi-episodes` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-episodes#inspect)

**Price:** $0.018896 per run in this example (actual price may vary) · **Modes:** sync

List all episodes of a Bilibili bangumi season by its season identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018896 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018896)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-episodes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-episodes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-episodes", "season_id": "33802"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-episodes', {'season_id': '33802'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-episodes", {
  "season_id": "33802"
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
	result, err := c.Run(ctx, "bilibili/bangumi-episodes", sandbase.Params{
		"season_id": "33802",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/bangumi-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `season_id` | string | yes | Season ID: the number, the ss form such as ss33802, or a link such as https://www.bilibili.com/bangumi/play/ss33802; the season_id of a bangumi_ranking or bangumi_index row works too. An episode (ep) link is not…  |
| `include_extras` | string |  | Set true to add trailers and clips; those rows carry section_title. Leave it out for the episodes only.  |

## Details

This endpoint returns the complete episode list for a specified Bilibili season in a single request. It requires a season ID, ss prefix format, or full season link. Optional inclusion flags append promotional clips and trailers alongside main episodes.

### Use cases

- Extract video IDs and episode metadata to retrieve transcripts and user comments.
- Catalog the full episode breakdown and duration lengths for anime or TV seasons.
- Collect cover art and episode titles to build an external media library interface.
- Track VIP access requirements and view metrics across all episodes in a season.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"season_id": "33802"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `season_id` | string | Yes | Season ID: the number, the ss form such as ss33802, or a link such as https://www.bilibili.com/bangumi/play/ss33802; the season_id of a bangumi_ranking or bangumi_index row works too. An episode (ep) link is not accepted. A season that does not exist returns an empty result. |
| `include_extras` | string | No | Set true to add trailers and clips; those rows carry section_title. Leave it out for the episodes only. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_episodes",
  "count": 13,
  "platform": "bilibili",
  "results": [
    {
      "aid": "626339509",
      "badge": "会员",
      "bangumi_title": "Re：从零开始的异世界生活 第二季 前半",
      "cid": "210288241",
      "cover_url": "https://i0.hdslb.com/bfs/archive/417d16c9ee4d496f69319987d0a26683e651c106.jpg",
      "duration_sec": 1721,
      "duration_seconds": 1721,
      "duration_text": "28:41",
      "episode_id": "330798",
      "extra_section_count": 1,
      "height": 1080,
      "index": 1,
      "is_vip_only": true,
      "long_title": "各自的誓言",
      "media_id": "28229233",
      "platform": "bilibili",
      "posted_at": "2020-07-08T15:00:00+00:00",
      "season_id": "33802",
      "short_url": "https://b23.tv/ep330798",
      "show_title": "第1话 各自的誓言",
      "title": "1",
      "url": "https://www.bilibili.com/bangumi/play/ep330798",
      "video_id": "BV1mt4y1Q74Q",
      "view_label": "已观看1.7亿次",
      "width": 1920
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of episode entries returned in the response array. |
| `results[].episode_id` | Unique numeric identifier for the episode. |
| `results[].video_id` | Standard Bilibili video identifier (BV ID) associated with the episode. |
| `results[].title` | Episode number label within the season. |
| `results[].long_title` | Specific subtitle or named title of the episode. |
| `results[].duration_seconds` | Episode run time expressed as total seconds. |
| `results[].is_vip_only` | Boolean indicator that shows whether viewing requires an active VIP membership. |
| `results[].posted_at` | Timestamp of when the episode became available on the platform. |

### Notes

- Accepts season IDs in raw numeric form, prefixed with ss (such as ss33802), or as full season URLs; individual episode links (ep) are rejected.
- Set include_extras to true to retrieve trailers and preview clips alongside normal episodes.
- Queries with invalid or non-existent season IDs return an empty results list.

### Pricing

$0.018896 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-episodes.json`](../../../catalog/models/bilibili/bangumi-episodes.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-episodes
