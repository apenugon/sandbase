# Bilibili Manga Rankings API: pricing, parameters and code examples

`bilibili/manga-ranking` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fmanga-ranking#inspect)

**Price:** $0.06 per run in this example (actual price may vary) · **Modes:** sync

List top-ranked series from Bilibili Manga leaderboards using optional board category filters. Returns metadata, follower counts, and ranking positions for up to 50 titles.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fmanga-ranking#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fmanga-ranking#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/manga-ranking"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/manga-ranking', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/manga-ranking", {});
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
	result, err := c.Run(ctx, "bilibili/manga-ranking", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/manga-ranking` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rank_type` | string |  | Which board: new (default), chinese, japanese, free, rising, bestselling or finished.  |

## Details

This endpoint returns up to 50 entries from a selected Bilibili Manga leaderboard. Users can filter by ranking categories such as new, rising, bestselling, or finished works. When no rank type is specified, the endpoint returns the leaderboard for new releases.

### Use cases

- Track top-performing new comic releases on Bilibili Manga over time.
- Identify trending Chinese or Japanese localized comics to study genre popularity.
- Collect series metadata and follower numbers for bestselling and finished titles.
- Detect breakout titles by comparing current leaderboard rank against previous rank.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/manga-ranking" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `rank_type` | string | No | Which board: new (default), chinese, japanese, free, rising, bestselling or finished. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "manga_ranking",
  "count": 50,
  "platform": "bilibili",
  "results": [
    {
      "authors": [
        "西修"
      ],
      "chapter_count": 111,
      "cover_url": "https://i0.hdslb.com/bfs/manga-static/c160c00ac7fb4a3d577fbd619bd5c3799799678a.png",
      "description": "想成为魔女的男人竟然那么无敌？",
      "follower_count": 162233,
      "id": "42022",
      "is_finished": false,
      "last_rank": 1,
      "latest_chapter_id": "2168938",
      "latest_chapter_label": "第111狩",
      "platform": "bilibili",
      "rank": 1,
      "styles": [
        "热血"
      ],
      "tags": [
        "阳光"
      ],
      "title": "魔男伊奇",
      "url": "https://manga.bilibili.com/detail/mc42022"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of manga entries returned in the response list. |
| `results[].id` | Unique identifier for the manga series. |
| `results[].title` | Title of the manga series. |
| `results[].rank` | Current position of the title on the leaderboard. |
| `results[].last_rank` | Previous position of the title on the leaderboard. |
| `results[].follower_count` | Number of users subscribed to or following the series. |
| `results[].chapter_count` | Total number of available chapters. |
| `results[].authors[]` | Names of authors, artists, or studios credited on the title. |
| `results[].is_finished` | Boolean status showing whether the series has concluded serialization. |

### Notes

- Accepted values for `rank_type` are `new`, `chinese`, `japanese`, `free`, `rising`, `bestselling`, and `finished`.
- Defaults to `new` when `rank_type` is omitted.
- Returns a single batch of up to 50 entries per request without page-based pagination.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/manga-ranking.json`](../../../catalog/models/bilibili/manga-ranking.json) · Store page: https://www.sandbase.ai/model/bilibili/manga-ranking
