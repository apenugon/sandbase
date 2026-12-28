# Instagram Profiles in Bulk API: pricing, parameters and code examples

`instagram/profiles-batch` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fprofiles-batch#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Fetch profile details, audience counts, and recent posts for multiple Instagram accounts using a list of usernames or URLs.

## Pricing

- Depends on parameters (`params.usernames`).

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.max(1.0, len(params.usernames ?? []) * 1.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fprofiles-batch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fprofiles-batch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/profiles-batch", "usernames": ["natgeo", "nasa"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/profiles-batch', {'usernames': ['natgeo', 'nasa']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/profiles-batch", {
  "usernames": [
    "natgeo",
    "nasa"
  ]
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
	result, err := c.Run(ctx, "instagram/profiles-batch", sandbase.Params{
		"usernames": []any{"natgeo", "nasa"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/profiles-batch` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows.  |
| `usernames` | array | yes | Instagram accounts for profiles_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Each entry is a username such as natgeo (a leading @ is dropped) or a profile link. List each account…  |
| `with_recent_posts` | string |  | Optional, defaults to true. Pass a JSON boolean only; strings such as "false" are rejected. Pass false when you do not need recent posts: the result may leave out recent_posts, and sometimes highlight_count and…  |

## Details

This endpoint returns comprehensive profile metadata, including follower metrics, verification status, and recent posts, for up to 20 Instagram accounts per request. Provide an array of usernames or profile links to retrieve batch information. You can optionally omit recent posts to receive profile data faster.

### Use cases

- Audit audience counts and engagement metrics across competitor accounts.
- Enrich influencer database records with current biographies and external links.
- Check verification badges and account categories across brand ambassadors.
- Retrieve the latest media items and reels for multiple creators simultaneously.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/profiles-batch" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"usernames": ["natgeo", "nasa"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `usernames` | array<string> | Yes | Instagram accounts for profiles_batch, as an array of up to 20 entries; a comma-separated string is not accepted. Each entry is a username such as natgeo (a leading @ is dropped) or a profile link. List each account once; a different capitalization is still the same account. A request with an unrecognized entry, a duplicate or more than 20 entries is rejected with a 422. Billed per account; accounts not found are listed in missed. If an account cannot be read right now but was read in the last 2 hours, its row is that earlier read, with fetched_at showing when it was read. |
| `with_recent_posts` | string | No | Optional, defaults to true. Pass a JSON boolean only; strings such as "false" are rejected. Pass false when you do not need recent posts: the result may leave out recent_posts, and sometimes highlight_count and business_address, usually comes back faster, and costs the same. |
| `limit` | integer | No | The most rows to return in this call, an integer of 1 or more. The default applies when you leave it out, and a call can return fewer rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profiles_batch",
  "count": 2,
  "platform": "instagram",
  "results": [
    {
      "account_type": "business",
      "avatar_hd_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-19/683576066_18653628823019133_9051036240972105113_n.jpg?_nc_cat=1&ig_cache_key=GAKLvih9nsRnYEVCAJlFVLiB...",
      "avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-19/683576066_18653628823019133_9051036240972105113_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key...",
      "bio": "Step into wonder and find your inner explorer with National Geographic 🌎",
      "bio_links_detail": [
        {
          "type": "external",
          "url": "http://visitstore.bio/natgeo"
        }
      ],
      "display_name": "National Geographic",
      "external_url": "http://visitstore.bio/natgeo",
      "external_urls": [
        {
          "url": "http://visitstore.bio/natgeo"
        }
      ],
      "fbid": "17841400573960012",
      "follower_count": 266981492,
      "following_count": 195,
      "has_reels": true,
      "highlight_count": 2,
      "input": "natgeo",
      "is_business": true,
      "is_private": false,
      "is_professional": true,
      "is_verified": true,
      "platform": "instagram",
      "post_count": 32322,
      "recent_posts": [
        {
          "audio_url": "https://scontent-lax7-1.cdninstagram.com/o1/v/t2/f2/m78/AQMqmiG4UOlXMvPbm53BdPQ_XxrYZdTWQlZzCC-7rflrINkwURFJMhpjNicn51TwXWB5AA6Ja1AGyBVpTGEbTB12cyLqTWruYn1vK...",
          "author_avatar_url": "https://scontent-lax3-1.cdninstagram.com/v/t51.82787-19/671228929_18580192582026754_8891876061107531151_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key...",
          "author_follower_count": 266981492,
          "author_id": "284634753",
          "author_is_private": false,
          "author_is_verified": true,
          "author_name": "Pixar",
          "author_username": "pixar",
          "coauthors": [
            "natgeo"
          ],
          "comment_count": 514,
          "duration_estimated": true,
          "duration_sec": 13,
          "hashtags": [
            "TheRealFindingNemo"
          ],
          "height": 1920,
          "id": "4052434852665353978",
          "image_url": "https://scontent-lax3-2.cdninstagram.com/v/t51.82787-15/960247535_18655362100026754_4032991296797586406_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=109&_nc_map=urlgen_...",
          "is_comments_disabled": false,
          "is_paid_partnership": false,
          "is_pinned": true,
          "like_count": 125931,
          "media_type": "video",
          "mentions": [
            "natgeo"
          ],
          "music": {
            "artist": "pixar",
            "audio_id": "28601665282843118",
            "is_original": true,
            "is_trending": false,
            "title": "Original audio",
            "url": "https://www.instagram.com/reels/audio/28601665282843118/"
          },
          "platform": "instagram",
          "post_id": "Dg9JAcch-b6",
          "posted_at": "2026-12-15T17:00:06+00:00",
          "product_type": "clips",
          "repost_count": 4162,
          "share_count": 18644,
          "tagged_users": [
            "natgeo"
          ],
          "text": "See you in reef city.\n\nDon’t miss @natgeo’s #TheRealFindingNemo, streaming on @disneyplus and @hulu 1/21 at 9p.\n\nWatch #FindingNemo on @disneyplus.",
          "url": "https://www.instagram.com/reel/Dg9JAcch-b6/",
          "video_hd_expires_at": "2027-01-01T02:45:18+00:00",
          "video_hd_height": 1920,
          "video_hd_url": "https://scontent-lax3-2.cdninstagram.com/o1/v/t2/f2/m367/AQMu4zuI-60xxv3VC_VrEtAeaY5ko8iQ-A_qqohEy6eTqBVgnKBk0JC78PyTjvF_MjDXb3am-Vg4GRlxIxXTdq0PM58XEQnWpcjm...",
          "video_url": "https://scontent-lax7-1.cdninstagram.com/o1/v/t2/f2/m86/AQOsiURVoAWuHmbLu7lOLxVK66Hj-I3VrIFRmPuxj6Ce-kyAwLpunF7aXa27fjJd9oWN1kos7DbNCHZeNQnB6UpkrEcKCHV1ful3T...",
          "video_url_expires_at": "2026-12-29T02:14:31+00:00",
          "width": 1080
        }
      ],
      "threads_username": "natgeo",
      "url": "https://www.instagram.com/natgeo/",
      "user_id": "787132",
      "username": "natgeo"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of profile records returned in the response. |
| `results[].username` | The Instagram handle of the retrieved profile. |
| `results[].follower_count` | The total number of accounts following this profile. |
| `results[].following_count` | The total number of accounts this profile follows. |
| `results[].is_verified` | Indicates whether the account has a verified badge. |
| `results[].bio_links_detail[].url` | The destination URL for an external link listed in the profile bio. |
| `results[].recent_posts[].like_count` | The number of likes received by a recent post. |
| `results[].recent_posts[].media_type` | The media format of the post, such as image or video. |

### Notes

- The usernames array accepts up to 20 unique account handles or full URLs per request, and requests with duplicates or more than 20 entries fail with a 422 status.
- Leading @ symbols in usernames are automatically ignored.
- Set with_recent_posts to false as a boolean to omit recent post arrays and accelerate response times.
- Accounts that cannot be accessed immediately may return cached data if retrieved within the previous 2 hours.

### Pricing

$0.001 per item in `usernames`. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/profiles-batch.json`](../../../catalog/models/instagram/profiles-batch.json) · Store page: https://www.sandbase.ai/model/instagram/profiles-batch
