# Threads Post Details by ID or URL API: pricing, parameters and code examples

`threads/web/post-detail-v4` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fpost-detail-v4#inspect)

**Price:** $0.002 per call · **Modes:** sync

Get comprehensive data for a public Threads post by providing its numeric ID, short code, or web URL. The response includes post content, author profile details, interaction counts, and media links.

## Pricing

- **$0.002 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fpost-detail-v4#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fpost-detail-v4#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/post-detail-v4", "post_id": "3734981665899734318"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/post-detail-v4', {'post_id': '3734981665899734318'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/web/post-detail-v4", {
  "post_id": "3734981665899734318"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "threads/web/post-detail-v4", sandbase.Params{
		"post_id": "3734981665899734318",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/web/post-detail-v4` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Full post URL  |
| `post_id` | string |  | Numeric post ID or short code  |

## Details

This API retrieves detailed information for a single Threads post using its post ID, short code, or full URL. It returns post captions, media assets, engagement counts, and author profile data. The response also includes related context such as parent thread items and the initial set of replies.

### Use cases

- Analyze post engagement metrics including likes, reposts, quotes, and direct replies.
- Extract media links for images, videos, or carousel slides attached to a post.
- Inspect thread context by reviewing parent posts and author follow-ups.
- Retrieve author profile data such as usernames, display names, and verification status.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/post-detail-v4" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"post_id": "3734981665899734318"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `post_id` | string | No | Numeric post ID or short code |
| `url` | string | No | Full post URL |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author_thread": [],
  "parent_thread": [],
  "pinned_replies": [],
  "post": {
    "accessibility_caption": null,
    "can_inline_expand_below": false,
    "caption": "I can’t tell you how proud I am to share this with you, an album that just feels so right. A forever thank you goes out to my mentors and friends Max and She...",
    "caption_is_edited": false,
    "carousel_media": [
      {
        "accessibility_caption": null,
        "id": "3734981661403426835_66109110437",
        "image_versions2": {
          "candidates": [
            {
              "height": 1440,
              "url": "https://scontent-ord5-2.cdninstagram.com/v/t51.82787-15/558969126_17913678132206438_6255604615928525863_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=103&_nc_map=urlgen_...",
              "width": 2159
            }
          ]
        },
        "media_type": 1,
        "original_height": 1440,
        "original_width": 2159,
        "pk": "3734981661403426835",
        "video_versions": []
      }
    ],
    "code": "DPVUglOjOUu",
    "direct_reply_count": 10060,
    "image_versions2": {
      "candidates": [
        {
          "height": 1440,
          "url": "https://scontent-ord5-2.cdninstagram.com/v/t51.82787-15/558969126_17913678132206438_6255604615928525863_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=103&_nc_map=urlgen_...",
          "width": 2159
        }
      ]
    },
    "is_pinned_to_profile": false,
    "is_post_unavailable": false,
    "is_reply": false,
    "like_count": 139800,
    "media_type": 8,
    "original_height": 1440,
    "original_width": 2159,
    "post_id": "3734981665899734318",
    "quote_count": 595,
    "reply_control": "everyone",
    "repost_count": 10945,
    "reshare_count": 1415,
    "taken_at": 1759464532,
    "user": {
      "full_name": "Taylor Swift",
      "has_onboarded_to_text_post_app": true,
      "id": "66109110437",
      "is_verified": true,
      "pk": "66109110437",
      "profile_pic_url": "https://scontent-ord5-1.cdninstagram.com/v/t51.82787-19/821175121_17959741689206438_6080643662580218672_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=100&_nc_map=ur...",
      "transparency_label": null,
      "username": "taylorswift"
    },
    "video_versions": [],
    "view_replies_cta_string": ""
  },
  "raw_json_size": 80790,
  "replies": [],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `post.post_id` | Unique numeric identifier of the post. |
| `post.caption` | Text content of the post. |
| `post.taken_at` | Unix timestamp indicating when the post was posted. |
| `post.like_count` | Total number of likes received by the post. |
| `post.direct_reply_count` | Total number of direct replies to the post. |
| `post.user.username` | Threads handle of the post author. |
| `post.carousel_media[].image_versions2.candidates[].url` | Direct URL to an image asset inside a carousel slide. |
| `success` | Indicates whether the request successfully retrieved the post data. |

### Notes

- Supply either post_id or url; if both are provided, the url value takes precedence.
- The post_id parameter accepts either a numeric ID or an alphanumeric short code.
- The replies, parent_thread, author_thread, and pinned_replies arrays return empty if no related posts exist.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/web/post-detail-v4.json`](../../../../catalog/models/threads/web/post-detail-v4.json) · Store page: https://www.sandbase.ai/model/threads/web/post-detail-v4
