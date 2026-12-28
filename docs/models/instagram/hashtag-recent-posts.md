# Instagram Hashtag Recent Posts API: pricing, parameters and code examples

`instagram/hashtag-recent-posts` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fhashtag-recent-posts#inspect)

**Price:** about $0.0012 per call · **Modes:** sync

Instagram posts published under a hashtag, newest first, read from its live chronological feed rather than a web search index. Built for monitoring: results arrive within a couple of minutes of posting, so engagement counts are usually still zero and reels do not appear (Instagram keeps those on a separate tab). For engagement-ranked results use instagram.hashtag_top_posts; for older relevance-ranked results use instagram.search_hashtag.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fhashtag-recent-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fhashtag-recent-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/hashtag-recent-posts", "hashtag": "skincare"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/hashtag-recent-posts', {'hashtag': 'skincare'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/hashtag-recent-posts", {
  "hashtag": "skincare"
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
	result, err := c.Run(ctx, "instagram/hashtag-recent-posts", sandbase.Params{
		"hashtag": "skincare",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/hashtag-recent-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Pagination cursor from a previous response's nextCursor.  |
| `hashtag` | string | yes | Hashtag to monitor, without the leading #.  |

## Details

Returns Instagram posts published under a hashtag, newest first, from the hashtag's chronological feed. You send a `hashtag` without the leading #, and each post includes caption, author, media links and counts.

### Use cases

- Monitor a brand or campaign hashtag and catch new posts within minutes of publishing.
- Spot new paid partnership posts in a niche like skincare by checking `paidPartnership`.
- Collect fresh creator accounts posting under a topic by reading `username`, `userId` and `verified`.
- Feed new post URLs into a moderation or reposting queue.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/hashtag-recent-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hashtag": "skincare"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `hashtag` | string | Yes | Hashtag to monitor, without the leading #. |
| `cursor` | string | No | Pagination cursor from a previous response's nextCursor. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_Kic15fMDA4fH3OYn2e--Sw",
    "posts": [
      {
        "avatarUrl": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-19/743081754_18056615780522…",
        "caption": "الليزر الكوري لتصغير الانف 🔥🔥🔥🔥#fypシ❤️💞❤️ #اكسبلورر #dubai #skincare #fforever",
        "comments": 0,
        "countsHidden": false,
        "createdUtc": 1793691103,
        "displayName": "Huda.altaaye",
        "hashtags": [
          "#fypシ❤️💞❤️"
        ],
        "height": 1760,
        "id": "4022091320108946819",
        "likes": 0,
        "media": [
          {
            "type": "photo",
            "url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/884648679_18085354025522…"
          }
        ],
        "mentions": []
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.posts[].url / data.posts[].shortcode` | Link to the post on Instagram and its short ID. The `shortcode` is the part of the URL after `/p/`. |
| `data.posts[].id` | Numeric ID of the post, returned as a string. |
| `data.posts[].caption` | Caption text of the post, including its hashtags. |
| `data.posts[].hashtags / data.posts[].mentions` | Lists of hashtags and @mentions found in the caption. Each hashtag keeps its leading `#`. |
| `data.posts[].username / data.posts[].displayName / data.posts[].userId` | Handle, display name and numeric account ID of the author. `displayName` can be an empty string. |
| `data.posts[].verified / data.posts[].private` | Whether the author account is verified and whether it is private. |
| `data.posts[].likes / data.posts[].comments` | Like and comment counts at the time of the call. They are often 0 on new posts. |
| `data.posts[].countsHidden` | `true` when the author hides the counts, so `likes` and `comments` of 0 do not mean no engagement. |
| `data.posts[].createdUtc` | Publish time as a Unix timestamp in seconds. |
| `data.posts[].media[].type / data.posts[].media[].url` | Type of each media item (such as `photo`) and its URL. Carousel posts list several items, and `carouselCount` gives the item count. |
| `data.posts[].productType / data.posts[].paidPartnership` | Post format, such as `feed` or `carousel_container`, and whether the post is marked as a paid partnership. |

### Notes

- Use `data.nextCursor` as the `cursor` parameter in the next request to get the next page of older posts.
- Send the hashtag without the leading #, for example `skincare`.
- Reels do not appear here. For engagement-ranked posts, call [Instagram Hashtag Top Posts](/apis/instagram/hashtag-top-posts).
- To get full details for one post, pass its URL or `shortcode` to [Instagram Post Details](/apis/instagram/post-detail).

### Pricing

Billed at the actual cost of each call, about $0.0012 for the request above. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/hashtag-recent-posts.json`](../../../catalog/models/instagram/hashtag-recent-posts.json) · Store page: https://www.sandbase.ai/model/instagram/hashtag-recent-posts
