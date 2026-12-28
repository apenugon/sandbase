# Instagram Account Insights and Posts API: pricing, parameters and code examples

`instagram/persona` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fpersona#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve profile details, audience metrics, persona classification, and recent posts for an Instagram account using a handle or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fpersona#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fpersona#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/persona", "username": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/persona', {'username': 'nasa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/persona", {
  "username": "nasa"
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
	result, err := c.Run(ctx, "instagram/persona", sandbase.Params{
		"username": "nasa",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/persona` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Identifies an Instagram account handle without the @ symbol or as a full profile URL. Used by profile, persona, user_posts, and reels to fetch account data, and by engagement to work out one account's engagement. The…  |

## Details

This endpoint returns public account metadata, persona evaluations, and recent content for a target Instagram user. It requires a username handle or complete profile URL to look up the account. Output includes engagement counters, verification status, external links, and feed media items.

### Use cases

- Evaluate creator authenticity, industry niche, and follower counts for partnership screening.
- Monitor engagement metrics including likes, comments, and shares across recent media posts.
- Extract external bio links and official social links attached to brand profiles.
- Audit profile details such as account type, verification badges, and privacy flags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/persona" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Identifies an Instagram account handle without the @ symbol or as a full profile URL. Used by profile, persona, user_posts, and reels to fetch account data, and by engagement to work out one account's engagement. The followers action returns only total follower counts, whereas followers_list and following_list return account lists. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "persona",
  "persona": {
    "authenticity": "High",
    "industry": "Space Exploration and Science",
    "niche": "Astronomy and Space Science",
    "summary": "The official account of NASA, sharing breathtaking imagery of the cosmos, updates on space missions, astronaut activities, and scientific breakthroughs in as..."
  },
  "platform": "instagram",
  "results": {
    "account_type": "business",
    "avatar_hd_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?_nc_cat=1&ig_cache_key=GBLhuwEsG5c225AAAAAAAADj9-wP...",
    "avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBL...",
    "bio": "Making the seemingly impossible, possible. ✨",
    "bio_links_detail": [
      {
        "title": "NASA.gov Homepage",
        "type": "external",
        "url": "https://www.nasa.gov"
      }
    ],
    "display_name": "NASA",
    "external_url": "https://www.nasa.gov",
    "external_urls": [
      {
        "title": "NASA.gov Homepage",
        "url": "https://www.nasa.gov"
      }
    ],
    "fbid": "17841401474538262",
    "follower_count": 104401068,
    "following_count": 92,
    "has_reels": true,
    "highlight_count": 7,
    "is_business": true,
    "is_private": false,
    "is_professional": true,
    "is_verified": true,
    "platform": "instagram",
    "post_count": 5070,
    "recent_posts": [
      {
        "accessibility_caption": "Photo shared by NASA on December 07, 2026 tagging @nasagoddard, @nasaroman, @nasauniverse, @whitehouse, and @nasaadmin. May be an image of text.",
        "author_avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.2885-19/29090066_159271188110124_1152068159029641216_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=GBL...",
        "author_follower_count": 104401068,
        "author_id": "528817151",
        "author_is_private": false,
        "author_is_verified": true,
        "author_name": "NASA",
        "author_username": "nasa",
        "coauthors": [
          "whitehouse"
        ],
        "comment_count": 7233,
        "height": 1350,
        "id": "4047129633062088525",
        "image_count": 7,
        "image_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
        "is_comments_disabled": false,
        "is_paid_partnership": false,
        "is_pinned": true,
        "like_count": 1532303,
        "media": [
          {
            "height": 1350,
            "image_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-15/946301959_18676285936049152_8966813607639299285_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
            "type": "image",
            "width": 1074
          }
        ],
        "media_type": "image",
        "mentions": [
          "NASARoman"
        ],
        "platform": "instagram",
        "post_id": "DgqSvVqn29N",
        "posted_at": "2026-12-07T20:31:10+00:00",
        "product_type": "carousel_container",
        "repost_count": 100484,
        "tagged_users": [
          "nasagoddard"
        ],
        "text": "The Nancy Grace Roman Space Telescope’s first images are here! Scroll through to see these seven breathtaking images, starting with the Carina Nebula Complex...",
        "url": "https://www.instagram.com/p/DgqSvVqn29N/",
        "video_count": 0,
        "width": 1074
      }
    ],
    "threads_username": "nasa",
    "url": "https://www.instagram.com/nasa/",
    "user_id": "528817151",
    "username": "nasa"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `persona.authenticity` | Estimated authenticity level determined for the account. |
| `persona.industry` | Industry classification assigned to the profile. |
| `results.follower_count` | Total count of accounts following the profile. |
| `results.is_verified` | Boolean flag indicating whether the account has a verified badge. |
| `results.bio_links_detail[].url` | Destination web address listed in the user's profile biography. |
| `results.recent_posts[].id` | Unique numerical identifier for the recent post. |
| `results.recent_posts[].like_count` | Total number of likes recorded on the post. |
| `results.recent_posts[].media_type` | Media classification of the item, such as image or video. |

### Notes

- The username parameter accepts a raw handle without the leading @ symbol or a full Instagram profile URL.
- Optional fields such as avatar_hd_url, category, highlight_count, and recent_posts may be absent depending on the request or account setup.
- The is_professional flag appears only for business profiles, and has_reels is set to true only when Reels appear among recent posts.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/persona.json`](../../../catalog/models/instagram/persona.json) · Store page: https://www.sandbase.ai/model/instagram/persona
