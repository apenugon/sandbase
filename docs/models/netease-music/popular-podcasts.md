# NetEase Cloud Music Popular Podcasts API: pricing, parameters and code examples

`netease-music/popular-podcasts` · data API · NetEase Cloud Music · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/netease-cloud-music.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=netease-music%2Fpopular-podcasts#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List popular podcasts on NetEase Cloud Music, including host details, category tags, episode counts, and play statistics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpopular-podcasts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=netease-music%2Fpopular-podcasts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "netease-music/popular-podcasts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('netease-music/popular-podcasts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("netease-music/popular-podcasts", {});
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
	result, err := c.Run(ctx, "netease-music/popular-podcasts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/netease-music/popular-podcasts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token.  |

## Details

Retrieve ranked popular podcasts from NetEase Cloud Music along with host profiles and performance metrics. The endpoint accepts an optional pagination token to browse through multiple pages of results.

### Use cases

- Track trending podcast shows and their ranking movements over time.
- Identify top podcast hosts across categories such as music and talk shows.
- Monitor bookmark counts and total plays for audio market research.
- Discover audio programs to populate podcast recommendation feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/netease-music/popular-podcasts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same filters. Each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "popular_podcasts",
  "count": 29,
  "next_page_token": "pt1.XS31S8OvP310G9XTrxW0vyoXJzwN8ib_NIx1E3eAzbS3dlOI84fHLG1fcxd7JIT1NFAVeqjI5UbJOGkTdBtSrYAHrQu-lgEfFwHUcQgyfyILLpdd1IsQewPk--UDvCa49b4oZQ8jubIwa61CWNCsCCIUx...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "netease_music",
  "results": [
    {
      "bookmark_count": 243092,
      "category_id": "2001",
      "category_name": "创作翻唱",
      "collected_at": "2026-12-27T09:05:29+00:00",
      "cover_url": "https://p2.music.126.net/Dk8SWIUBmiiutKNK3rXRYw==/109951163773467863.jpg",
      "created_at": "2019-01-05T05:08:03+00:00",
      "creator_id": "426366432",
      "creator_name": "四十只烤翅",
      "description": "四合院现场，粗粝而动人",
      "episode_count": 33,
      "id": "792544462",
      "is_paid": false,
      "platform": "netease_music",
      "play_count": 187599280,
      "rank": 1,
      "title": "四只烤翅",
      "url": "https://music.163.com/#/djradio?id=792544462"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the podcast. |
| `results[].title` | The title of the podcast show. |
| `results[].rank` | The current position on the popularity leaderboard. |
| `results[].creator_name` | The display name of the podcast host or channel owner. |
| `results[].category_name` | The genre or category name assigned to the podcast. |
| `results[].play_count` | The total number of times episodes from this podcast have been played. |
| `results[].bookmark_count` | The total number of subscribers who bookmarked the podcast. |
| `results[].episode_count` | The total number of episodes available in the podcast. |
| `next_page_token` | The cursor string used to request the subsequent page of podcasts. |

### Notes

- Leave out page_token on the initial request to fetch the first page.
- Supply next_page_token from the previous response as page_token to fetch the next page.
- Each page returns up to roughly 30 podcast entries.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/netease-music/popular-podcasts.json`](../../../catalog/models/netease-music/popular-podcasts.json) · Store page: https://www.sandbase.ai/model/netease-music/popular-podcasts
