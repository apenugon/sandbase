# Instagram User Stories (V3) API: pricing, parameters and code examples

`instagram/v3/user-stories` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/instagram.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fv3%2Fuser-stories#inspect)

**Price:** $0.008 per call · **Modes:** sync

Returns active Instagram stories posted by a user within the last 24 hours. Queries data using the target profile username.

## Pricing

- **$0.008 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv3%2Fuser-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fv3%2Fuser-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/v3/user-stories", "username": "instagram"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/v3/user-stories', {'username': 'instagram'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/v3/user-stories", {
  "username": "instagram"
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
	result, err := c.Run(ctx, "instagram/v3/user-stories", sandbase.Params{
		"username": "instagram",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/v3/user-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Instagram username (required)  |

## Details

Returns the active Instagram stories a user posted in the last 24 hours. It needs one input, the profile `username`. Each story item includes its type, shortcode, thumbnail and, for videos, a video URL.

### Use cases

- Archive the photo and video URLs of a brand account's current stories before they expire.
- Check whether a profile has posted any story today by reading `count`.
- Separate photo stories from video stories using `story_type` or `is_video` to route media to different processing steps.
- Collect story shortcodes and IDs for a watchlist of accounts and log them over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/v3/user-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "instagram"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Instagram username (required) |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "_rid": "35c9da38f3372",
  "count": 3,
  "items": [
    {
      "caption_text": null,
      "code": "DfPRX4yNRpE",
      "comment_count": null,
      "expiring_at": null,
      "id": "4021509400575679044_25025320",
      "is_video": false,
      "like_count": null,
      "media_type": 1,
      "owner": {
        "full_name": "Instagram",
        "is_verified": true,
        "pk": "25025320",
        "username": "instagram"
      },
      "pk": "4021509400575679044",
      "shortcode": "DfPRX4yNRpE",
      "story_type": "photo"
    }
  ],
  "reels": {
    "25025320": {
      "items": [
        {
          "caption_text": null,
          "code": "DfPRX4yNRpE",
          "comment_count": null,
          "expiring_at": null,
          "id": "4021509400575679044_25025320",
          "is_video": false,
          "like_count": null,
          "media_type": 1
        }
      ]
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of story items returned for the user. |
| `items[].id` | Story ID in the form `<media pk>_<owner pk>`. |
| `items[].pk` | Numeric ID of the story media, as a string. |
| `items[].code / items[].shortcode` | Short code of the story media. Both fields hold the same value in this response. |
| `items[].story_type / items[].is_video / items[].media_type` | Type of the story. `story_type` is `photo` or `video`, `is_video` is a boolean, and `media_type` is `1` for the photo and `2` for the videos in this response. |
| `items[].thumbnail_url` | URL of the preview image for the story. |
| `items[].video_url` | URL of the video file. It is `null` for photo stories. |
| `items[].owner.username / items[].owner.full_name / items[].owner.is_verified` | Username, display name and verified status of the account that posted the story. |
| `items[].owner.pk` | Numeric ID of the account that posted the story. |
| `reels` | Object keyed by the owner's numeric ID, such as `25025320`. Each entry holds an `items` list with the same stories in a shorter form, without media URLs. |

### Notes

- A `target not found` error usually means the account has no active stories right now (stories expire after 24 hours) or is private. The call is not charged.
- Pass the profile name as `username`, for example `instagram`.
- Fields such as `taken_at`, `expiring_at`, `like_count`, `comment_count` and `view_count` came back as `null` for these stories, so do not rely on them.
- Use [Instagram User Highlights (V3)](/apis/instagram/v3/user-highlights) to get the profile's highlights.
- To get the numeric account ID from a username, call [Instagram User ID Lookup](/apis/instagram/v3/user-id-by-username).

### Pricing

$0.008 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [Instagram Comment Bulk Translation](/apis/instagram/v3/bulk-translate-comments): Returns bulk translations for multiple Instagram comments using a list of comment identifiers.
- [Instagram Comment Replies (V3)](/apis/instagram/v3/comment-replies): Returns child comment replies for a specific Instagram comment using the post media ID and parent comment ID.
- [Instagram Explore Feed](/apis/instagram/v3/explore): Returns curated sectional items from the Instagram explore feed, including layout formats and feed types.

---
Machine-readable: [`catalog/models/instagram/v3/user-stories.json`](../../../../catalog/models/instagram/v3/user-stories.json) · Store page: https://www.sandbase.ai/model/instagram/v3/user-stories
