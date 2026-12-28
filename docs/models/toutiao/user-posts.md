# Toutiao Posts by User API: pricing, parameters and code examples

`toutiao/user-posts` · data API · Toutiao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/toutiao.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=toutiao%2Fuser-posts#inspect)

**Price:** $0.001–$0.005 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve posts, articles, and videos from a specific Toutiao user profile using their secUid token or profile URL. Filter content by feed tab and page through historical posts with cursor tokens.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=20 | 0.001 |
| limit=100 | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "toutiao/user-posts", "user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('toutiao/user-posts', {'user_id': 'MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("toutiao/user-posts", {
  "user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw"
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
	result, err := c.Run(ctx, "toutiao/user-posts", sandbase.Params{
		"user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/toutiao/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tab` | string |  | Selects the profile feed tab in user_posts. Allowed values are all (default), article, video, ugc, and short_video. It does not alter item detail types.  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `user_id` | string | yes | Target user profile token or secUid, typically starting with MS4w. A full Toutiao profile URL can also be passed in this field. It does not accept display nicknames or short numeric UIDs.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns a list of publications from a specified Toutiao creator. It accepts a user security token or profile link, an optional content tab filter, and page tokens for pagination. Each item includes text content, media links, timestamps, and engagement metrics.

### Use cases

- Track new articles and video uploads from specific news outlets or creators.
- Monitor engagement metrics such as reads, plays, and likes on a creator's public feed.
- Extract historical post archives from public profiles for media research.
- Collect video durations and thumbnail assets for multimedia content analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/toutiao/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Target user profile token or secUid, typically starting with MS4w. A full Toutiao profile URL can also be passed in this field. It does not accept display nicknames or short numeric UIDs. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `tab` | string | No | Selects the profile feed tab in user_posts. Allowed values are all (default), article, video, ugc, and short_video. It does not alter item detail types. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 20,
  "next_page_token": "pt1.TXvnr1rlObPEWLQPqv-xa3AQUIM1y8M9B2dN7pIozZx2WXQemGMjjtS03dPfmT7hDJmh3Mce8xmTqKhcnFEa1BdzOMhI-skexZLWCKbio5Ky3wFxX2cqSACQ3xgpexiqYDQc7ntUfxayKi100qMLJGGYq...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "toutiao",
  "results": [
    {
      "author_name": "闪电新闻",
      "comment_count": 0,
      "cover": "https://p3-sign.toutiaoimg.com/tos-cn-i-tjoges91tu/b221922c604dcc7e9d4a85c5a628ae44~300x196_cs.jpeg?_iz=31826&bid=11&from=article.profile_all&gid=77239954224...",
      "id": "7723995422443733523",
      "image_urls": [
        "https://p3-sign.toutiaoimg.com/tos-cn-i-tjoges91tu/b221922c604dcc7e9d4a85c5a628ae44~400x400_cs.webp?_iz=31826&bid=11&from=article.profile_all&gid=77239954224..."
      ],
      "like_count": 0,
      "platform": "toutiao",
      "posted_at": "2026-12-27 22:47:22",
      "read_count": 2,
      "share_count": 0,
      "text": "齐鲁网·闪电新闻12月27日讯 闪电新闻专访13岁“炒面小孩哥” ，他坦言已回校上课，炒面摊从日售百份跌到不足十份！接受采访时他透露，过去一天收入一两千元，现在出摊两个小时，只卖出6单，“不知道怎么回事，生意很差很差。",
      "title": "13岁“炒面小孩哥”已回校上课 炒面摊从日售百份跌到不足十份：过去一天收入一两千元 现在出摊两个小时 只卖出6单",
      "type": "article",
      "url": "https://www.toutiao.com/article/7723995422443733523/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action name executed by the API endpoint. |
| `count` | The number of post records returned in the current response. |
| `next_page_token` | Cursor string used in the next request to retrieve the subsequent page of results. |
| `pagination.has_more` | Boolean indicating whether additional posts are available for retrieval. |
| `results[].id` | Unique numeric identifier string for the post or video. |
| `results[].author_name` | Display name of the user who published the post. |
| `results[].title` | Headline or title of the post or video. |
| `results[].type` | Content format type, such as article or short_video. |
| `results[].posted_at` | Timestamp showing when the item appeared on the platform. |
| `results[].read_count` | Total recorded view count for article content. |

### Notes

- The user_id field requires a secUid token typically starting with MS4w or a full profile link; display nicknames and short numeric UIDs are not supported.
- The tab parameter allows filtering results to all, article, video, ugc, or short_video feeds.
- Pass the next_page_token into page_token on subsequent calls to retrieve further results until has_more returns false.
- The limit parameter controls the number of items per request from 1 to 100, with a default value of 20.

### Pricing

$0.001 per block of 20 rows: the default 20 rows cost $0.001, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/toutiao/user-posts.json`](../../../catalog/models/toutiao/user-posts.json) · Store page: https://www.sandbase.ai/model/toutiao/user-posts
