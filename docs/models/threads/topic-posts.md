# Threads Posts Under a Topic API: pricing, parameters and code examples

`threads/topic-posts` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ftopic-posts#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List posts tagged with a specific topic or community on Threads. Filter results by topic name and sort by popularity or recency.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ftopic-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ftopic-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/topic-posts", "topic": "bakingthreads"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/topic-posts', {'topic': 'bakingthreads'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/topic-posts", {
  "topic": "bakingthreads"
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
	result, err := c.Run(ctx, "threads/topic-posts", sandbase.Params{
		"topic": "bakingthreads",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/topic-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order for topic_posts, location_posts and trend_posts: top for most popular (default) or recent for newest.  |
| `topic` | string | yes | Topic or community name for topic_posts, such as bakingthreads, with or without #.  |
| `topic_id` | string |  | Topic ID for topic_posts: a post's topic_id or the id of a communities row. Optional; results are more precise with it.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last…  |

## Details

Retrieve posts associated with a designated Threads topic or community tag. Requests require a topic name, with optional parameters for topic identifiers and sort preference. Results return post copy, author details, engagement metrics, and embedded media assets.

### Use cases

- Track conversations and emerging trends within specific topic communities.
- Monitor public engagement and opinion around targeted subjects.
- Identify active participants and high-engagement posts in niche interest groups.
- Collect user-generated media and links associated with a shared topic tag.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/topic-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic": "bakingthreads"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic` | string | Yes | Topic or community name for topic_posts, such as bakingthreads, with or without #. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Order for topic_posts, location_posts and trend_posts: top for most popular (default) or recent for newest. |
| `topic_id` | string | No | Topic ID for topic_posts: a post's topic_id or the id of a communities row. Optional; results are more precise with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_posts",
  "count": 10,
  "next_page_token": "pt1.0U5jKksyxuAYtAwz0DJ87X2kalv3AI-Slr_YH5iLfa-zjMaucvlY8Bn6WaBSg6LsZJeobM9zs0x7NdXToQmJEo3T3MjaBifFlYcgwtk9pP8ce1ZPDz0umzqfCcEcj3I31rUQQxfzTtD6iWyQYaE9Iq45a...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "author_avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-19/613094250_17886031959424538_1977220381608535587_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=100&_nc_map=ur...",
      "author_badge": {
        "type": "MEMBER"
      },
      "author_id": "72929000537",
      "author_is_private": false,
      "author_is_verified": false,
      "author_name": "Katie Skorupski",
      "author_username": "foxydoodleski13",
      "code": "DhdLrQuljkp",
      "comment_count": 3,
      "counts_hidden": false,
      "id": "4061453790368643369",
      "image_count": 3,
      "image_urls": [
        "https://scontent-lax3-2.cdninstagram.com/v/t51.82787-15/960727914_17936172813424538_5472173198551634205_n.jpg?stp=cp6_dst-jpegr_e35_tt6&_nc_cat=100&_nc_map=u..."
      ],
      "is_edited": false,
      "is_federated": false,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "language": "en",
      "like_count": 3,
      "media": [
        {
          "alt_text": "Photo by Katie Skorupski on December 27, 2026. May be an image of kitchen appliance, kitchenware and text.",
          "height": 3168,
          "type": "image",
          "url": "https://scontent-lax3-2.cdninstagram.com/v/t51.82787-15/960727914_17936172813424538_5472173198551634205_n.jpg?stp=cp6_dst-jpegr_e35_tt6&_nc_cat=100&_nc_map=u...",
          "width": 2376
        }
      ],
      "media_type": "carousel",
      "media_url": "https://scontent-lax3-2.cdninstagram.com/v/t51.82787-15/960727914_17936172813424538_5472173198551634205_n.jpg?stp=cp6_dst-jpegr_e35_tt6&_nc_cat=100&_nc_map=u...",
      "platform": "threads",
      "posted_at": "2026-12-27T14:50:42+00:00",
      "quote_count": 0,
      "reply_control": "everyone",
      "repost_count": 0,
      "text": "I need help I’ve had this sweet 7-quart girl a few weeks now and she needs a name.  She likes making cookies and frosting but has had the grinder on her for ...",
      "thread_id": "17967073811999479",
      "thread_length": 1,
      "thread_position": 1,
      "topic": "Baking Threads",
      "topic_emoji": "🥖",
      "topic_id": "18382464616068587",
      "topic_info": {
        "display_name": "Baking Threads",
        "id": "18317136106118601",
        "is_community": true,
        "member_count": 126661,
        "name": "bakingthreads",
        "url": "https://www.threads.com/search?q=bakingthreads&serp_type=tags&tag_id=18317136106118601"
      },
      "topic_is_community": true,
      "topic_name": "Baking Threads",
      "url": "https://www.threads.com/@foxydoodleski13/post/DhdLrQuljkp"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the Threads post. |
| `results[].text` | The text body of the post. |
| `results[].author_username` | The username of the account that posted the entry. |
| `results[].like_count` | Total count of likes on the post. |
| `results[].comment_count` | Total count of replies on the post. |
| `results[].media[].url` | Direct link to an image or video attached to the post. |
| `results[].topic_info.member_count` | Total member count for the associated topic community. |
| `next_page_token` | Pagination token required to fetch the next set of 10 posts. |

### Notes

- The topic parameter accepts names with or without the leading '#' character.
- Each page yields up to 10 posts, and page tokens remain valid for 24 hours.
- Results can be sorted by 'top' for popularity (default) or 'recent' for newest entries.
- Author follower counts are not returned in this endpoint and require a profile lookup using the author username.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/topic-posts.json`](../../../catalog/models/threads/topic-posts.json) · Store page: https://www.sandbase.ai/model/threads/topic-posts
