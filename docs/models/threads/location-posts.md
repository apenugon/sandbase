# Threads Posts by Location API: pricing, parameters and code examples

`threads/location-posts` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Flocation-posts#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List posts tagged with a specific location ID on Threads, with options to sort by popularity or recency.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Flocation-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Flocation-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/location-posts", "location_id": "1095776834684111"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/location-posts', {'location_id': '1095776834684111'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/location-posts", {
  "location_id": "1095776834684111"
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
	result, err := c.Run(ctx, "threads/location-posts", sandbase.Params{
		"location_id": "1095776834684111",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/location-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string |  | Location name for location_posts. Optional.  |
| `sort` | string |  | Order for topic_posts, location_posts and trend_posts: top for most popular (default) or recent for newest.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last…  |
| `location_id` | string | yes | Location ID for location_posts: the id inside location on a post returned by another action.  |

## Details

This endpoint retrieves public Threads posts tagged with a specific location ID. It requires the location identifier and optionally accepts a location name and a sort order. Each item returns post content, author details, attached media, and engagement counters.

### Use cases

- Track user discussions and visitor experiences around specific venues or landmarks.
- Identify top-performing media and high-engagement content tagged at destination spots.
- Monitor real-time community activity and photography within designated geographical areas.
- Collect author handles from location-tagged content to query user profile details.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/location-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location_id": "1095776834684111"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `location_id` | string | Yes | Location ID for location_posts: the id inside location on a post returned by another action. |
| `name` | string | No | Location name for location_posts. Optional. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Order for topic_posts, location_posts and trend_posts: top for most popular (default) or recent for newest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "location_posts",
  "count": 10,
  "next_page_token": "pt1.JJd3sMsY5DqkzKVZmSGeTl_JUTFTae6djoucljoIAlpPPpvJepzP7ygBxb6rEvGW3GOWMaBzjQ4hsj0t2UtgKo1h9U_-HQdfOZDAd0dL1MnCp3yNoO7qgmEdxz8JB5h6eBch3XnxHmzZwHWerbw-tX-DE...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "author_avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.2885-19/475146130_482115494657051_5305709983124240175_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=102&_nc_map=urlge...",
      "author_id": "72102787420",
      "author_is_private": false,
      "author_is_verified": false,
      "author_name": "Sweety Mahato",
      "author_username": "ck_choti_04",
      "code": "Dapu163geIe",
      "comment_count": 3,
      "counts_hidden": false,
      "hashtags": [
        "sonababa"
      ],
      "id": "3938885364592271902",
      "image_count": 1,
      "image_urls": [
        "https://scontent-lax7-1.cdninstagram.com/v/t39.30808-6/743777371_1743885490133730_3255742888657611211_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_bu..."
      ],
      "is_edited": false,
      "is_federated": false,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "language": "en",
      "like_count": 15,
      "location_info": {
        "id": "1095776834684111",
        "name": "Chandil Dam"
      },
      "media": [
        {
          "alt_text": "Photo by Sweety Mahato on July 11, 2026.",
          "height": 2048,
          "type": "image",
          "url": "https://scontent-lax7-1.cdninstagram.com/v/t39.30808-6/743777371_1743885490133730_3255742888657611211_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_bu...",
          "width": 1152
        }
      ],
      "media_type": "image",
      "media_url": "https://scontent-lax7-1.cdninstagram.com/v/t39.30808-6/743777371_1743885490133730_3255742888657611211_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_bu...",
      "platform": "threads",
      "posted_at": "2026-07-11T12:09:08+00:00",
      "quote_count": 0,
      "reply_control": "everyone",
      "repost_count": 0,
      "text": "Chandil Dam 🌄🌿\n#sonababa \n#nature",
      "thread_id": "18107155670091741",
      "thread_length": 1,
      "thread_position": 1,
      "url": "https://www.threads.com/@ck_choti_04/post/Dapu163geIe",
      "video_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the post. |
| `results[].text` | The text content of the post. |
| `results[].author_username` | The Threads handle of the user who shared the post. |
| `results[].like_count` | The total number of likes received by the post. |
| `results[].comment_count` | The total number of replies on the post. |
| `results[].location_info.name` | The name of the location associated with the post. |
| `results[].media[].url` | The direct link to an attached media asset. |
| `next_page_token` | The cursor string used to fetch the subsequent page of results. |

### Notes

- Set location_id using the location identifier returned in post metadata from other endpoints.
- Results return up to 10 posts per page, and page tokens remain valid for 24 hours.
- The sort parameter accepts 'top' for highest engagement or 'recent' for newest entries.
- Author follower counts are not returned directly; use author_username with the profile endpoint to view follower counts.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/location-posts.json`](../../../catalog/models/threads/location-posts.json) · Store page: https://www.sandbase.ai/model/threads/location-posts
