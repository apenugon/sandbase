# iQIYI Category Hot Lists API: pricing, parameters and code examples

`iqiyi/hot-lists` · data API · iQIYI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/iqiyi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=iqiyi%2Fhot-lists#inspect)

**Price:** $0.011749 per run in this example (actual price may vary) · **Modes:** sync

List trending titles across iQIYI search categories, including TV series, movies, and animations. Filter by category name and specify the number of results up to 20.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.011749 |
| limit=20 | 0.011749 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.011749 * Math.ceil(Math.min(20.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fhot-lists#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=iqiyi%2Fhot-lists#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iqiyi/hot-lists"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('iqiyi/hot-lists', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("iqiyi/hot-lists", {});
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
	result, err := c.Run(ctx, "iqiyi/hot-lists", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/iqiyi/hot-lists` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. default `20`; range 1–20 |
| `category` | string |  | Which list: trending (default), tv_series, short_drama, free, movie, variety_shows, animation, kids, comic_drama, documentary or knowledge.  |

## Details

This endpoint returns ranked search hot lists from iQIYI across 11 content categories such as movies, animations, and variety shows. Users can specify the category name and set a result limit up to 20 titles. Returned album identifiers can connect directly to downstream episode and popularity endpoints.

### Use cases

- Track top-ranked drama series and movies on iQIYI in real time.
- Collect popular album identifiers to feed into episode and viewership analysis pipelines.
- Compare category-level popularity trends across Chinese entertainment genres like variety shows and animations.
- Display current streaming leaderboards on media dashboards and entertainment apps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/iqiyi/hot-lists" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Which list: trending (default), tv_series, short_drama, free, movie, variety_shows, animation, kids, comic_drama, documentary or knowledge. |
| `limit` | integer | No | Rows to return, 1 to 20 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hot_lists",
  "count": 20,
  "platform": "iqiyi",
  "results": [
    {
      "album_id": "6291888097295101",
      "category": "热搜",
      "corner_icon_url": "https://pic0.iqiyipic.com/lequ/20230919/re.svg",
      "id": "6958487920561200",
      "image_url": "https://pic0.iqiyipic.com/image/20261208/21/d4/a_101912251_m_601_m1.jpg",
      "platform": "iqiyi",
      "rank": 1,
      "tags_text": "综艺 / 9.3分 / 邓超 陈赫",
      "title": "哈哈哈哈哈特别篇",
      "update_text": "今日更新"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of items returned in the response. |
| `results[].album_id` | Unique identifier for the album or series on iQIYI. |
| `results[].rank` | Current position of the title on the hot list. |
| `results[].title` | Official name of the video title or series. |
| `results[].image_url` | URL for the title poster or thumbnail image. |
| `results[].tags_text` | Metadata summary displaying genre, score, release year, or cast members. |
| `results[].update_text` | Status text displaying schedule or renewal information. |

### Notes

- Supported categories include trending, tv_series, short_drama, free, movie, variety_shows, animation, kids, comic_drama, documentary, and knowledge.
- The limit parameter accepts an integer from 1 to 20 and defaults to 20.
- Each call returns at most 20 entries for the selected category without pagination.

### Pricing

$0.011749 per block of 20 rows: the default 20 rows cost $0.011749, up to 20 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/iqiyi/hot-lists.json`](../../../catalog/models/iqiyi/hot-lists.json) · Store page: https://www.sandbase.ai/model/iqiyi/hot-lists
