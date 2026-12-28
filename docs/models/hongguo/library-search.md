# Hongguo Short Drama Catalog Search API: pricing, parameters and code examples

`hongguo/library-search` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Flibrary-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Hongguo short dramas matching keywords across titles, cast names, and genre tags. Returns series metadata, episode counts, heat scores, and engagement metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Flibrary-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Flibrary-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/library-search", "keyword": "重生"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/library-search', {'keyword': '重生'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/library-search", {
  "keyword": "重生"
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
	result, err := c.Run(ctx, "hongguo/library-search", sandbase.Params{
		"keyword": "重生",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/library-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words that appear in a series title, its cast names or its genre tags, up to 50 characters; several words separated by spaces must all match.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 series per page. Each page is one call; the last page has…  |

## Details

This endpoint searches the Hongguo short drama catalog using keywords matched against titles, actors, or tags. It returns 10 series per page ordered by exact title matches first, followed by titles, cast, and tags sorted by popularity heat score. Results include identifiers, cover art, episode counts, heat values, ratings, bookmarks, and like counts.

### Use cases

- Find short dramas matching specific keywords, actor names, or theme tags.
- Monitor engagement metrics such as heat scores, bookmarks, and likes for specific series.
- Track episode counts and completion status for drama titles.
- Compile catalog lists of related series based on shared genre tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/library-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "重生"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words that appear in a series title, its cast names or its genre tags, up to 50 characters; several words separated by spaces must all match. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 10 series per page. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "library_search",
  "count": 10,
  "next_page_token": "pt1.CsJuLs3Cp1XoBzVXabmT-t2CUVf42KgT918NlLZ_OAHP2D-nQgvJg0rPsB3PDA1bqYdCfwBGzioKdWJkfr-PHrKCS63dZNqoHsX35vhOollwvz4jLnQNUv2xwiBk4uS-8o1T8Ul_QQXB383VP6Sb14Yg8...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "bookmark_count": 108,
      "collected_at": "2026-12-27T08:40:26+00:00",
      "cover_url": "https://p3-reading-sign.fqnovelpic.com/novel-pic/cb30eb4ef82dd8874a24683acc0a9f1d~tplv-81nmtwyey9-superreso-aifit:1200:0.image?lk3s=253f70db&x-expires=180333...",
      "description": "富二代酒后飙车，撞死了我的妻女，可事后他非但毫无悔意，还把十万块钱甩在了我的脸上，他说我们的命只值十万，我拒绝和解，坚持为妻女讨回公道，没想到他们竟盗取了我的信息借了一千万网贷，最后我被讨债的打手逼到跳楼，再次睁眼，我又回到了车祸的那天晚上，当我恢复知觉时，发现自己正坐在一张街边长凳上，心中不由得生起疑惑，我不是...",
      "episode_count": 10,
      "fetched_at": "2026-12-24T23:23:53+00:00",
      "hot_score": 8277235,
      "hot_score_label": "827万热度",
      "id": "7586961396022135833",
      "is_finished": true,
      "license_no": "（番茄）网微剧备字（2025）第541897号",
      "like_count": 38,
      "platform": "hongguo",
      "rank": 1,
      "search_total_count": 23141,
      "status_label": "全10集",
      "tags": [],
      "title": "重生",
      "url": "https://hongguoduanju.com/detail?series_id=7586961396022135833"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the short drama series on Hongguo. |
| `results[].title` | Title of the short drama series. |
| `results[].hot_score` | Numerical heat value assigned by the platform representing popularity. |
| `results[].episode_count` | Total number of episodes available for the series. |
| `results[].is_finished` | Boolean indicating whether the series has concluded. |
| `results[].like_count` | Total number of likes received by the series. |
| `results[].bookmark_count` | Total number of users who bookmarked the series. |
| `results[].search_total_count` | Total count of series matching the query across all pages. |
| `next_page_token` | Token passed to retrieve the subsequent page of results. |

### Notes

- Keywords can contain multiple words separated by spaces up to 50 characters, and all words must match.
- Results return 10 items per page; pass next_page_token back as page_token to fetch subsequent pages.
- Series released within the past 24 to 48 hours may not be indexed immediately.
- Numbers rounded by the platform are returned as estimated integers with original strings preserved in corresponding *_label fields.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/library-search.json`](../../../catalog/models/hongguo/library-search.json) · Store page: https://www.sandbase.ai/model/hongguo/library-search
