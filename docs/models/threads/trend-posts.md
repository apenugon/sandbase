# Threads Posts in a Trend API: pricing, parameters and code examples

`threads/trend-posts` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ftrend-posts#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List public Threads posts associated with a specific trending topic using its trend identifier and keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ftrend-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ftrend-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/trend-posts", "keyword": "coffee", "trend_id": "1635213951738679"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/trend-posts', {'keyword': 'coffee', 'trend_id': '1635213951738679'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/trend-posts", {
  "keyword": "coffee",
  "trend_id": "1635213951738679"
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
	result, err := c.Run(ctx, "threads/trend-posts", sandbase.Params{
		"keyword": "coffee",
		"trend_id": "1635213951738679",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/trend-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order for topic_posts, location_posts and trend_posts: top for most popular (default) or recent for newest.  |
| `keyword` | string | yes | Specifies the search query to find public posts using search or creator profiles using discover_profiles. In trend_posts it is the trend's search term, the keyword of a trending row. In search_suggest it is the text…  |
| `trend_id` | string | yes | Trend ID for trend_posts: the id of a trending row, or trend.id on a post. Once a trend leaves the trending list, its posts may no longer be found.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last…  |

## Details

This endpoint returns public posts categorized under a specific Threads trend. Requests take a trend keyword and trend ID, with optional sorting by top or recent items. The response provides text content, engagement counts, media links, and author details.

### Use cases

- Track public conversations and sentiment around viral trending events.
- Analyze media types and hashtags associated with a specific news topic.
- Discover active accounts participating in high-volume trending discussions.
- Benchmark engagement metrics across top posts within a given trend.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/trend-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "coffee", "trend_id": "1635213951738679"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search query to find public posts using search or creator profiles using discover_profiles. In trend_posts it is the trend's search term, the keyword of a trending row. In search_suggest it is the text typed in the search box, up to 50 characters. The discover_profiles action operates asynchronously, so the initial task status response must not be parsed as the final creator list. |
| `trend_id` | string | Yes | Trend ID for trend_posts: the id of a trending row, or trend.id on a post. Once a trend leaves the trending list, its posts may no longer be found. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Order for topic_posts, location_posts and trend_posts: top for most popular (default) or recent for newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trend_posts",
  "count": 10,
  "next_page_token": "pt1.V4r0JUPVfq026OxZODzj7wLhL6xrNLAAem8zJHuQ6O7c-OmOvfDyc5cVN4uob7VevPIw6f24s4-dVDJpovbvuuYjltqZiB5XFne1rMTEY-NS0vpAV_Rdh5yQdJuMWwlAUiAzXikFYYwYGFg6l6qK2EQbH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "ai_label": "C2PA_METADATA",
      "author_avatar_url": "https://scontent-iad3-1.cdninstagram.com/v/t51.82787-19/565556479_17844832908591763_5833727852092234233_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=100&_nc_map=ur...",
      "author_id": "77614135762",
      "author_is_private": false,
      "author_is_verified": false,
      "author_name": "AngelGuardian",
      "author_username": "morehedvincent",
      "code": "DhdEj5UFgfY",
      "comment_count": 0,
      "counts_hidden": false,
      "id": "4061422497866057688",
      "image_count": 1,
      "image_urls": [
        "https://scontent-iad6-1.cdninstagram.com/v/t51.82787-15/970806668_17920705593575295_1387079422189689178_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=110&_nc_map=urlgen_..."
      ],
      "is_edited": false,
      "is_federated": false,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "like_count": 0,
      "media": [
        {
          "alt_text": "Photo by AngelGuardian on December 27, 2026. May be an image of text.",
          "height": 1440,
          "type": "image",
          "url": "https://scontent-iad6-1.cdninstagram.com/v/t51.82787-15/970806668_17920705593575295_1387079422189689178_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=110&_nc_map=urlgen_...",
          "width": 1440
        }
      ],
      "media_type": "image",
      "media_url": "https://scontent-iad6-1.cdninstagram.com/v/t51.82787-15/970806668_17920705593575295_1387079422189689178_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=110&_nc_map=urlgen_...",
      "platform": "threads",
      "posted_at": "2026-12-27T13:48:32+00:00",
      "quote_count": 0,
      "reply_control": "everyone",
      "repost_count": 0,
      "text": "God jul",
      "thread_id": "17882385603650495",
      "thread_length": 1,
      "thread_position": 1,
      "trend_info": {
        "id": "1635213951738679",
        "keyword": "coffee",
        "on_trending_list": false,
        "url": "https://www.threads.com/search?q=coffee&serp_type=timely_topics&trend_fbid=1635213951738679"
      },
      "url": "https://www.threads.com/@morehedvincent/post/DhdEj5UFgfY",
      "video_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the post. |
| `results[].text` | Text content of the post. |
| `results[].author_username` | Account handle of the post's author. |
| `results[].like_count` | Total number of likes on the post. |
| `results[].media[].url` | Direct URL to the image or video file attached to the post. |
| `results[].trend_info.id` | Identifier of the trend associated with the post. |
| `results[].trend_info.on_trending_list` | Flag indicating whether the topic is currently on the active trending list. |
| `next_page_token` | Pagination token required to access the subsequent page of results. |

### Notes

- Requests require both keyword and trend_id, and trends that leave the active list may stop returning posts.
- Author follower counts are not included; look up an author's username via profile endpoints to find their follower totals.
- Each page contains up to 10 posts, and returned page tokens remain valid for 24 hours.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/trend-posts.json`](../../../catalog/models/threads/trend-posts.json) · Store page: https://www.sandbase.ai/model/threads/trend-posts
