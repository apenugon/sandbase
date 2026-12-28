# NodeSeek Category Posts API: pricing, parameters and code examples

`nodeseek/category-posts` · data API · NodeSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nodeseek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nodeseek%2Fcategory-posts#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List posts from a specific NodeSeek category using its category slug or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fcategory-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fcategory-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodeseek/category-posts", "category": "daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nodeseek/category-posts', {'category': 'daily'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nodeseek/category-posts", {
  "category": "daily"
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
	result, err := c.Run(ctx, "nodeseek/category-posts", sandbase.Params{
		"category": "daily",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nodeseek/category-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string | yes | The slug of a NodeSeek category, the last part of its link, such as daily, tech, review or trade; the category_id from post_detail works too. Case does not matter.  |
| `page_token` | string |  | Page token for category_posts and comments. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. category_posts pages hold up…  |

## Details

This endpoint returns a feed of posts listed within a specified NodeSeek category, such as tech, trade, or daily discussions. It requires a category slug or identifier and accepts an optional page token for browsing sequential pages. Each page provides summary metadata including post titles, links, author names, and category tags.

### Use cases

- Track new discussion threads within specialized topic categories like trade or tech.
- Collect thread URLs and post IDs to retrieve full body text with the detail endpoint.
- Monitor community activity levels across different forum categories over time.
- Build category-specific feeds for community dashboards and forum aggregators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nodeseek/category-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | The slug of a NodeSeek category, the last part of its link, such as daily, tech, review or trade; the category_id from post_detail works too. Case does not matter. |
| `page_token` | string | No | Page token for category_posts and comments. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. category_posts pages hold up to 30 posts and comments pages up to 10 replies; each page is one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_posts",
  "count": 101,
  "next_page_token": "pt1.qPZ9L4oDEZvxruFLSO8MC9Ai7qsgj8_PK-ixIeQe3e7VCXTwtDxJf4kMcsldoj2Jr3bqxV_QB-KNnhX4oP3uxvsiuzKEEj6M-Fn1Ee0HSIT58e0ZfDBfe0wfVYe9g8YRM_BQ5hSGKCiRmjBDbWSC0SNaS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "nodeseek",
  "results": [
    {
      "author_username": "斯巴达",
      "category": "日常",
      "collected_at": "2026-12-27T08:41:57+00:00",
      "id": "1033",
      "platform": "nodeseek",
      "rank": 1,
      "title": "[小白入门科普]   服务器行业黑话大全  持续更新中.......",
      "url": "https://www.nodeseek.com/post-1033-1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total count of items found or processed for the listing. |
| `next_page_token` | The token needed to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of posts are available. |
| `pagination.page` | The numerical index of the current results page. |
| `results[].id` | The unique numerical identifier for the post thread. |
| `results[].title` | The title of the forum post. |
| `results[].author_username` | The username of the forum member who started the thread. |
| `results[].category` | The localized display name of the category containing the post. |
| `results[].url` | The direct web address of the forum thread. |

### Notes

- Each page delivers up to 30 posts in forum order.
- To access subsequent pages, pass the returned next_page_token value into page_token while keeping the category unchanged.
- Full post body content is not included in this endpoint; use post_detail to retrieve thread content.
- Pinned posts can appear at the top of the list and may omit author_username or category values.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nodeseek/category-posts.json`](../../../catalog/models/nodeseek/category-posts.json) · Store page: https://www.sandbase.ai/model/nodeseek/category-posts
