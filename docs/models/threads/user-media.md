# Threads User Media Posts API: pricing, parameters and code examples

`threads/user-media` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fuser-media#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List media-focused posts including images, carousels, and videos from a targeted Threads account.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fuser-media#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fuser-media#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/user-media", "username": "zuck"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/user-media', {'username': 'zuck'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/user-media", {
  "username": "zuck"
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
	result, err := c.Run(ctx, "threads/user-media", sandbase.Params{
		"username": "zuck",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/user-media` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last…  |

## Details

This endpoint returns media posts from a specified Threads profile, including direct media links, image metadata, video durations, and engagement metrics. It requires a profile handle or profile URL and optionally accepts a pagination token. Each response provides up to 10 posts per page.

### Use cases

- Extract direct video and image URLs shared by a specific Threads profile.
- Track engagement counts such as likes, reposts, and comments on visual content.
- Archive carousel albums and post captions from target accounts.
- Audit accessibility data by inspecting media alt text and video audio indicators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/user-media" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "zuck"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not accept full profile URLs; user_replies, user_media, user_reposts, followers_list, following_list and engagement also accept a profile link such as https://www.threads.com/@mosseri. The followers action returns aggregate follower counts; use followers_list and following_list for the accounts themselves. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 posts and is one call. Tokens last 24 hours; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_media",
  "count": 10,
  "next_page_token": "pt1.5e-UIn093mSBV2h3rI19cTGVFL9pnbsY5NxfNOEl_6lxLEYB7MD--zA5ELT-SqDPFHGoZfbpFZR38kCF4Wb1TQVXw76RPqX7uvOv31ChbHMqOhFT_0I0vyGRfoUP9iP_ByLUuXB01nQ6YWZa4XJAuHt5C...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "author_avatar_url": "https://scontent-lax7-1.cdninstagram.com/v/t51.82787-19/825322135_17989325280103224_1252773933700107438_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=107&_nc_map=ur...",
      "author_follower_count": 6510279,
      "author_id": "63055343223",
      "author_is_private": false,
      "author_is_verified": true,
      "author_name": "Mark Zuckerberg",
      "author_username": "zuck",
      "code": "DhD-7YKEjlC",
      "comment_count": 10639,
      "counts_hidden": false,
      "id": "4054360848835164482",
      "image_count": 3,
      "image_urls": [
        "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/958174126_18664168873058217_4515666456998533438_n.jpg?stp=dst-jpegr_e35_tt6&_nc_cat=1&ig_cache_key=ND..."
      ],
      "is_edited": false,
      "is_federated": false,
      "is_paid_partnership": false,
      "is_pinned": false,
      "is_reply": false,
      "is_spoiler": false,
      "language": "en",
      "like_count": 461095,
      "media": [
        {
          "alt_text": "Photo by Mark Zuckerberg on December 17, 2026. May be an image of baby and text.",
          "height": 1440,
          "type": "image",
          "url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/958174126_18664168873058217_4515666456998533438_n.jpg?stp=dst-jpegr_e35_tt6&_nc_cat=1&ig_cache_key=ND...",
          "width": 1440
        }
      ],
      "media_type": "carousel",
      "media_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/958174126_18664168873058217_4515666456998533438_n.jpg?stp=dst-jpegr_e35_tt6&_nc_cat=1&ig_cache_key=ND...",
      "platform": "threads",
      "posted_at": "2026-12-17T19:58:18+00:00",
      "quote_count": 395,
      "reply_control": "everyone",
      "repost_count": 2762,
      "share_count": 7861,
      "text": "Welcome baby Leo! ❤️",
      "thread_id": "18138623839680039",
      "thread_length": 1,
      "thread_position": 1,
      "url": "https://www.threads.com/@zuck/post/DhD-7YKEjlC",
      "video_count": 0
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the Threads post. |
| `results[].media_type` | Format of the attached content, such as carousel or video. |
| `results[].media[].url` | Direct URL pointing to the image or video file. |
| `results[].media[].alt_text` | Descriptive accessibility text associated with an image item. |
| `results[].video_duration_seconds` | Length of the attached video in seconds. |
| `results[].like_count` | Total count of likes received by the post. |
| `results[].comment_count` | Total number of replies and comments on the post. |
| `next_page_token` | Token passed into the next request to fetch the following page of posts. |

### Notes

- The username field accepts a Threads handle with or without the @ symbol, or a full profile link.
- Each page delivers up to 10 posts, and tokens expire after 24 hours.
- The final page of results omits the next_page_token field.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/user-media.json`](../../../catalog/models/threads/user-media.json) · Store page: https://www.sandbase.ai/model/threads/user-media
