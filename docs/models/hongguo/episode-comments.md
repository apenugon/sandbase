# Hongguo Short Drama Episode Comments API: pricing, parameters and code examples

`hongguo/episode-comments` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fepisode-comments#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List viewer comments for a specific episode of a Hongguo short drama series using its series ID, website link, or app share link. Returns comment text, engagement metrics, author metadata, and pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fepisode-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fepisode-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/episode-comments", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/episode-comments', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/episode-comments", {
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
	result, err := c.Run(ctx, "hongguo/episode-comments", sandbase.Params{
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

Same call via the path form: `POST /v1/api/hongguo/episode-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |
| `episode` | integer |  | Which episode, 1 to 5; episode 1 when left out. The Hongguo website publishes only the first 5 episodes of each series, so later ones are not available; other values are rejected.  |
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |

## Details

This endpoint delivers viewer comments for individual episodes of a Hongguo series, returning up to 20 comments per page. It requires a series identifier, site URL, or share link, and accepts an optional episode index from 1 to 5. Each result provides the comment text, author profile information, like count, reply count, and timestamps.

### Use cases

- Analyze viewer sentiment and reactions across early episodes of short drama series.
- Track audience engagement metrics such as like and reply volumes on individual drama episodes.
- Extract community feedback to evaluate narrative hooks and audience retention.
- Identify top-ranked viewer remarks and active commentators for content monitoring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/episode-comments" \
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
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "episode_comments",
  "count": 20,
  "next_page_token": "pt1.VHCgJSazpy9FHLu2Nra8J03Qyu2ccxAwc-9m_cAnNgbCJSvASBt5Sw5orMQr7wWV1WwqL2qSQECbd7Ei_CcZtrJRKgs5y_HqPtASfsWuWoKdmN4B_Wj_JzbAuA54dE_ScyVjA8duk6ABWT7Vu5mxiJVz0...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/tos-cn-i-1yzifmftcy/385e506f996d4a17a4a2b61cc996cac6~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800894...",
      "author_name": "张木音",
      "collected_at": "2026-12-27T08:40:11+00:00",
      "episode_index": 1,
      "id": "7712630989987709758",
      "item_id": "v1_RkFJ7cllMOwtidYodqvp-3gAmY8",
      "like_count": 1348,
      "platform": "hongguo",
      "post_id": "v1_RkFJ7cllMOwtidYodqvp-3gAmY8",
      "posted_at": "2026-11-27T01:54:37+00:00",
      "rank": 1,
      "reply_count": 35,
      "text": "看到 1000 集这数字我直接安心了，别的剧看完一集等更新等到怀疑人生，这个够我踏踏实实看到过年。二狗子一个只想种地娶媳妇的庄稼汉，捡个葫芦一路走到修仙界，最难得的是他没被神仙路子带飘，心里始终惦记那几亩田。这种开头苦、慢慢翻盘、又不搞打打杀杀乱开挂的剧，才是真下饭，1000 集我先囤着慢慢啃。"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of comment records returned in the current response page. |
| `next_page_token` | Pagination token to pass into the next request to fetch the subsequent page of comments. |
| `pagination.has_more` | Indicates whether additional pages of comments remain available. |
| `results[].id` | Unique identifier for the comment. |
| `results[].text` | Main content text of the comment. |
| `results[].author_name` | Display name of the user who submitted the comment. |
| `results[].like_count` | Total number of likes received by the comment. |
| `results[].reply_count` | Total number of replies associated with the comment. |
| `results[].posted_at` | Timestamp indicating when the comment was submitted in ISO 8601 format. |
| `results[].episode_index` | Sequential number of the episode to which the comment belongs. |

### Notes

- The url parameter accepts a raw numeric series ID, website detail or player URLs, or mobile app share links.
- The episode parameter only accepts integers from 1 to 5, defaulting to 1 when omitted; requests for later episodes are rejected.
- Pagination returns 20 items per call and requires setting page_token to the exact next_page_token string from the previous response.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/episode-comments.json`](../../../catalog/models/hongguo/episode-comments.json) · Store page: https://www.sandbase.ai/model/hongguo/episode-comments
