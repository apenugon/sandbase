# Hongguo Short Drama Episode Metrics API: pricing, parameters and code examples

`hongguo/episode-stats` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fepisode-stats#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Get engagement metrics, including like and comment counts, for a specific episode of a Hongguo drama series using a series URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fepisode-stats#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fepisode-stats#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/episode-stats", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/episode-stats', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/episode-stats", {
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
	result, err := c.Run(ctx, "hongguo/episode-stats", sandbase.Params{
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

Same call via the path form: `POST /v1/api/hongguo/episode-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |
| `episode` | integer |  | Which episode, 1 to 5; episode 1 when left out. The Hongguo website publishes only the first 5 episodes of each series, so later ones are not available; other values are rejected.  |

## Details

This endpoint returns engagement statistics such as like counts and comment totals for an individual episode in a Hongguo short drama. It requires a series identifier, web link, or app share link, and optionally accepts an episode index. If an episode number is not specified, it defaults to retrieving the first episode.

### Use cases

- Track audience engagement across the opening episodes of a trending drama.
- Compare like-to-comment ratios to measure viewer interaction on specific episodes.
- Monitor engagement drop-off between episode one and later available episodes.
- Retrieve video item identifiers to index episode media assets in internal databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/episode-stats" \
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
  "action": "episode_stats",
  "platform": "hongguo",
  "results": {
    "collected_at": "2026-12-27T08:40:20+00:00",
    "comment_count": 10199,
    "episode_index": 1,
    "item_id": "v1_RkFJ7cllMOwtidYodqvp-3gAmY8",
    "like_count": 735005,
    "platform": "hongguo",
    "series_id": "7703596559572667454"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed API operation. |
| `platform` | The name of the short drama platform. |
| `results.collected_at` | The ISO 8601 timestamp indicating when the episode metrics were retrieved. |
| `results.comment_count` | The total number of comments submitted on the episode. |
| `results.episode_index` | The sequential number of the episode within the series. |
| `results.item_id` | The unique identifier of the episode video. |
| `results.like_count` | The total number of likes registered on the episode. |
| `results.series_id` | The unique identifier of the drama series. |

### Notes

- Accepts a numeric series ID, an official website link, or an app share URL.
- The episode parameter only accepts integers from 1 to 5; requests for other episode numbers fail because the web platform only provides the first 5 episodes.
- The episode parameter defaults to 1 when omitted from the request.
- Play counts are not tracked or returned by the platform for individual episodes.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/episode-stats.json`](../../../catalog/models/hongguo/episode-stats.json) · Store page: https://www.sandbase.ai/model/hongguo/episode-stats
