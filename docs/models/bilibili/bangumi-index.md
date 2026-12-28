# Bilibili Anime and Film Catalog API: pricing, parameters and code examples

`bilibili/bangumi-index` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-index#inspect)

**Price:** $0.027 per run in this example (actual price may vary) · **Modes:** sync

List anime, movies, series, and documentaries from the Bilibili library with category and ranking filters. Filter by media category and sort by views, ratings, or follower counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.027 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.027)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-index#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-index#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-index"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-index', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-index", {});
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
	result, err := c.Run(ctx, "bilibili/bangumi-index", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/bangumi-index` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: most_followed (default), most_viewed, top_rated, newest (release date) or recently_updated. Keep it the same while you page.  |
| `order` | string |  | Direction: desc (default) from high to low or new to old, asc the other way. top_rated only goes desc; asc with it returns 422.  |
| `page_token` | string |  | Page token. Each page has 20 titles and is one call. Leave it out for the first page, then pass back next_page_token as received, with season_type, sort and order unchanged; the last page has no next_page_token.  |
| `season_type` | string |  | What to browse: anime (default), chinese_anime, movie, documentary, tv or variety.  |

## Details

This endpoint returns paginated listings of media from Bilibili's catalog, including anime, movies, TV series, documentaries, and variety shows. Requests accept media categories, sort criteria, and sorting direction. Responses include title metadata, ratings, episode counts, and pagination tokens.

### Use cases

- Tracking top-rated animated series on Bilibili.
- Monitoring newly released Chinese animation titles and episodes.
- Cataloging documentary and film titles for entertainment databases.
- Auditing popularity metrics such as subscriber counts across media genres.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-index" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `order` | string | No | Direction: desc (default) from high to low or new to old, asc the other way. top_rated only goes desc; asc with it returns 422. |
| `page_token` | string | No | Page token. Each page has 20 titles and is one call. Leave it out for the first page, then pass back next_page_token as received, with season_type, sort and order unchanged; the last page has no next_page_token. |
| `season_type` | string | No | What to browse: anime (default), chinese_anime, movie, documentary, tv or variety. |
| `sort` | string | No | Order: most_followed (default), most_viewed, top_rated, newest (release date) or recently_updated. Keep it the same while you page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_index",
  "count": 20,
  "next_page_token": "pt1.5rCQNrgJ4dwvLsxArrMKjHQg4Rqh1Yt1b6Y5oinONwu-E-kJMqynFItzkJ2dJmcXIzpn7oLRzjCX2s-VxpYFJY2Aj-PDb-dwJuqScTwf_423O8dQp6R4CJAfjPqgrES7Y9vKgsJYbJqhEK6UG77pGO8Dz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "badge": "大会员",
      "cover_url": "https://i0.hdslb.com/bfs/bangumi/image/6c1ca4159442a6de3577bbee5e583be72b00499f.jpg",
      "first_episode_id": "15014",
      "is_finished": true,
      "is_vip_only": true,
      "latest_episode_label": "全11话",
      "media_id": "835",
      "platform": "bilibili",
      "rating": 9.6,
      "rating_scale": 5,
      "season_id": "835",
      "season_type": "anime",
      "sort_label": "554.3万追番",
      "subtitle": "难忘的催泪夏天",
      "title": "我们仍未知道那天所看见的花的名字。",
      "total_count": 924,
      "url": "https://www.bilibili.com/bangumi/play/ss835"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token string used in subsequent requests to fetch the next page of results. |
| `pagination.has_more` | Boolean indicator showing whether additional pages exist. |
| `results[].title` | Official title of the show, anime, or film. |
| `results[].season_id` | Unique identifier for the season or media release. |
| `results[].rating` | Average user rating score for the media item. |
| `results[].sort_label` | Metric display text representing the selected sort dimension, such as subscriber or view totals. |
| `results[].is_vip_only` | Boolean flag indicating whether viewing access requires a VIP membership badge. |
| `results[].url` | Direct URL link to view the media entry on Bilibili. |

### Notes

- Each page returns up to 20 titles; pass next_page_token into page_token to fetch subsequent pages.
- Sorting by top_rated only supports desc order, and requesting asc returns a 422 error.
- Keep season_type, sort, and order consistent across consecutive pagination requests.
- The final page omits next_page_token and sets pagination.has_more to false.

### Pricing

$0.027 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-index.json`](../../../catalog/models/bilibili/bangumi-index.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-index
