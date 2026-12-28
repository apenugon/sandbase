# Twitter Single Tweet Details API: pricing, parameters and code examples

`twitter/web-v2/tweet-detail` · data API · Twitter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/twitter.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fweb-v2%2Ftweet-detail#inspect)

**Price:** $0.02 per call · **Modes:** sync

Get comprehensive data and engagement metrics for an individual post using its unique ID.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb-v2%2Ftweet-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb-v2%2Ftweet-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/web-v2/tweet-detail", "tweet_id": "1808168603721650364"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/web-v2/tweet-detail', {'tweet_id': '1808168603721650364'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/web-v2/tweet-detail", {
  "tweet_id": "1808168603721650364"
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
	result, err := c.Run(ctx, "twitter/web-v2/tweet-detail", sandbase.Params{
		"tweet_id": "1808168603721650364",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/web-v2/tweet-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tweet_id` | string | yes | Tweet ID  |

## Details

This endpoint retrieves the complete GraphQL payload for a single post on X (Twitter). It requires a valid numeric post ID as input. The response includes text content, author information, attached media, and engagement metrics such as favorites, retweets, and views.

### Use cases

- Inspect engagement metrics such as view, favorite, and retweet counts for a specific post.
- Extract author profile metadata and verification status associated with a post.
- Retrieve attached photo or video media URLs and display dimensions.
- Archive individual post content and conversation identifiers for compliance tracking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/web-v2/tweet-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tweet_id": "1808168603721650364"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tweet_id` | string | Yes | Tweet ID |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "tweetResult": {
      "result": {
        "__typename": "Tweet",
        "cashtag_attachments": [],
        "core": {
          "user_results": {
            "result": {
              "__typename": "User",
              "action_counts": {
                "favorites_count": 265102
              },
              "affiliates_highlighted_label": {
                "label": "..."
              },
              "avatar": {
                "image_url": "https://pbs.twimg.com/profile_images/2122506092437504001/NSS4RHyZ_normal.jpg"
              },
              "banner": {
                "image_url": "https://pbs.twimg.com/profile_banners/44196397/1774145451"
              },
              "core": {
                "created_at": "Tue Jun 02 20:12:29 +0000 2009",
                "name": "Elon Musk",
                "screen_name": "elonmusk"
              },
              "follow_request_sent": false,
              "has_graduated_access": true,
              "id": "VXNlcjo0NDE5NjM5Nw==",
              "is_blue_verified": true,
              "location": {
                "location": ""
              },
              "media_permissions": {
                "can_media_tag": false
              },
              "notifications_settings": {
                "notifications_enabled": false
              },
              "parody_commentary_fan_label": "None",
              "pinned_items": {
                "tweet_ids_str": "..."
              },
              "possibly_sensitive": false,
              "privacy": {
                "protected": false
              },
              "professional": {
                "category": "...",
                "professional_type": "Creator",
                "rest_id": "1679729435447275522"
              },
              "profile_bio": {
                "description": "https://t.co/ZdBx5WABYx",
                "entities": "..."
              },
              "profile_image_shape": "Circle",
              "profile_metadata": {
                "profile_interstitial_type": ""
              },
              "profile_translation": {
                "translator_type": "none"
              },
              "relationship_counts": {
                "followers": 239321490,
                "following": 1439
              },
              "relationship_perspectives": {
                "blocked_by": false,
                "blocking": false,
                "followed_by": false,
                "following": false,
                "live_following": false,
                "muting": false
              },
              "rest_id": "44196397",
              "super_follow_eligible": true,
              "super_followed_by": false,
              "super_following": false,
              "tweet_counts": {
                "media_tweets": 4815,
                "tweets": 114983
              },
              "verification": {
                "verified": false
              },
              "website": {
                "url": ""
              }
            }
          }
        },
        "edit_control": {
          "edit_tweet_ids": [
            "1808168603721650364"
          ],
          "editable_until_msecs": "1719939563000",
          "edits_remaining": "5",
          "is_edit_eligible": true
        },
        "grok_analysis_button": true,
        "grok_annotations": {},
        "grok_translated_post_with_availability": {
          "is_available": false
        },
        "is_translatable": false,
        "legacy": {
          "bookmark_count": 6506,
          "bookmarked": false,
          "conversation_id_str": "1808168603721650364",
          "created_at": "Tue Jul 02 15:59:23 +0000 2024",
          "display_text_range": [
            0
          ],
          "entities": {
            "media": [
              {
                "display_url": "pic.x.com/TRIa13TWdY",
                "expanded_url": "https://x.com/elonmusk/status/1808168603721650364/photo/1",
                "ext_media_availability": "...",
                "features": "...",
                "id_str": "1808168600894689280",
                "indices": "...",
                "media_key": "3_1808168600894689280",
                "media_results": "...",
                "media_url_https": "https://pbs.twimg.com/media/GRfnwy5X0AAwIK2.jpg",
                "original_info": "...",
                "sizes": "...",
                "type": "photo",
                "url": "https://t.co/TRIa13TWdY"
              }
            ]
          },
          "extended_entities": {
            "media": [
              {
                "display_url": "pic.x.com/TRIa13TWdY",
                "expanded_url": "https://x.com/elonmusk/status/1808168603721650364/photo/1",
                "ext_media_availability": "...",
                "features": "...",
                "id_str": "1808168600894689280",
                "indices": "...",
                "media_key": "3_1808168600894689280",
                "media_results": "...",
                "media_url_https": "https://pbs.twimg.com/media/GRfnwy5X0AAwIK2.jpg",
                "original_info": "...",
                "sizes": "...",
                "type": "photo",
                "url": "https://t.co/TRIa13TWdY"
              }
            ]
          },
          "favorite_count": 280346,
          "favorited": false,
          "full_text": "The New York Times is attacking *your* freedom of speech! https://t.co/TRIa13TWdY",
          "id_str": "1808168603721650364",
          "is_quote_status": false,
          "lang": "en",
          "possibly_sensitive": false,
          "possibly_sensitive_editable": true,
          "quote_count": 3897,
          "reply_count": 18244,
          "retweet_count": 51745,
          "retweeted": false,
          "user_id_str": "44196397"
        },
        "rest_id": "1808168603721650364",
        "unmention_data": {},
        "views": {
          "count": "53723584",
          "state": "EnabledWithCount"
        }
      }
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.tweetResult.result.rest_id` | Unique string identifier of the requested post. |
| `data.tweetResult.result.core.user_results.result.core.name` | Display name of the user who authored the post. |
| `data.tweetResult.result.core.user_results.result.core.screen_name` | Username handle of the author without the leading symbol. |
| `data.tweetResult.result.legacy.full_text` | Complete raw text content of the post. |
| `data.tweetResult.result.legacy.created_at` | UTC timestamp string indicating when the post was generated. |
| `data.tweetResult.result.legacy.favorite_count` | Total number of likes received by the post. |
| `data.tweetResult.result.legacy.retweet_count` | Total count of times other users reposted the content. |
| `data.tweetResult.result.views.count` | Total number of impressions or views recorded for the post. |
| `data.tweetResult.result.legacy.entities.media[].media_url_https` | Secure direct URL for an image or media asset attached to the post. |

### Notes

- The tweet_id parameter must be supplied as a numeric string.
- The primary post object and its metadata are nested inside data.tweetResult.result.
- If the specified post is private, hidden, or does not exist, the tweetResult object may return empty or lack standard legacy fields.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/web-v2/tweet-detail.json`](../../../../catalog/models/twitter/web-v2/tweet-detail.json) · Store page: https://www.sandbase.ai/model/twitter/web-v2/tweet-detail
