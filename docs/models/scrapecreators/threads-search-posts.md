# ScrapeCreators Threads Search Posts API: pricing, parameters and code examples

`scrapecreators/threads-search-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/scrapecreators.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=scrapecreators%2Fthreads-search-posts#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Searches Threads for posts matching a keyword, returning up to 10 results with caption text, like_count, reshare_count, direct_reply_count, user info, and image_versions2.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=scrapecreators%2Fthreads-search-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=scrapecreators%2Fthreads-search-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/threads-search-posts", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/threads-search-posts', {'query': 'coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("scrapecreators/threads-search-posts", {
  "query": "coffee"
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
	result, err := c.Run(ctx, "scrapecreators/threads-search-posts", sandbase.Params{
		"query": "coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/scrapecreators/threads-search-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `query` | string | yes | Keyword to search for.  |

## Details

Searches Threads for posts matching a specified text query and returns up to 10 matching results. Each result includes post text, engagement counts, author profile details, and media assets like images or videos. It requires a search query string and optionally accepts a flag to trim the response payload.

### Use cases

- Monitoring brand or product mentions across Threads in real time.
- Tracking trending discussions and hashtag usage around specific topics.
- Analyzing user engagement metrics such as likes and replies for niche keywords.
- Discovering creators and influencers actively posting about a given industry.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/threads-search-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword to search for. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "posts": [
    {
      "__isXDTTextAppMediaInterface": "XDTMediaDict",
      "accessibility_caption": null,
      "additional_like_count": null,
      "ai_label_info": null,
      "audience": null,
      "audio": null,
      "canonical_url": null,
      "caption": {
        "can_translate": null,
        "has_translation": null,
        "pk": "18120438379821765",
        "text": "#coffee",
        "text_translation": null
      },
      "caption_add_on": null,
      "caption_is_edited": false,
      "carousel_media": null,
      "code": "DgYMHWNlJIj",
      "detected_language": "en",
      "fbid": "18120438376821765",
      "gen_ai_detection_method": {
        "detection_method": "NONE"
      },
      "giphy_media_info": null,
      "has_audio": true,
      "has_high_risk_gen_ai_inform_treatment": null,
      "has_viewer_saved": null,
      "id": "4042033947009651235_66796198428",
      "image_versions2": {
        "candidates": [
          {
            "height": 1136,
            "url": "https://scontent-phl2-1.cdninstagram.com/v/t51.71878-15/935255502_1643518057515156_6749424816894008935_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=104&_nc_map=urlgen_b...",
            "width": 640
          }
        ]
      },
      "injected": null,
      "is_dash_eligible": 1,
      "is_paid_partnership": false,
      "like_and_view_counts_disabled": false,
      "like_count": 7,
      "logging_info_token": "GCBjN2ZkNjQ0ZTc5ZTU0MWZmOTk5MjYzOGYxZmFmMTJhMVgTNDA0MjAzMzk0NzAwOTY1MTIzNSgDdmNuAA==",
      "media_overlay_info": null,
      "media_type": 2,
      "metaPlace": null,
      "meta_place": null,
      "number_of_qualities": null,
      "organic_tracking_token": "eyJ2ZXJzaW9uIjo2LCJwYXlsb2FkIjp7ImlzX2FuYWx5dGljc190cmFja2VkIjpmYWxzZSwidXVpZCI6IkF2cGV1ZmZiVFN6SE1wM0hKbUF3ME9nNDA0MjAzMzk0NzAwOTY1MTIzNSIsInNlcnZlcl90b2tlb...",
      "original_height": 1280,
      "original_lang_for_translations": null,
      "original_width": 720,
      "permalink": "https://www.threads.com/@parekhrb1622/post/DgYMHWNlJIj",
      "pk": "4042033947009651235",
      "product_type": "feed",
      "sharing_friction_info": {
        "sharing_friction_payload": null,
        "should_have_sharing_friction": false
      }
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `posts` | List of post objects matching the search query. |
| `posts[].id` | Unique identifier for the post. |
| `posts[].caption.text` | The plain text content of the post caption, including hashtags and mentions. |
| `posts[].like_count` | Total number of likes received by the post. |
| `posts[].taken_at` | Publication timestamp of the post in Unix epoch seconds. |
| `posts[].permalink` | Direct canonical web URL to view the post on Threads. |
| `posts[].text_post_app_info.direct_reply_count` | Total count of direct replies made to this post. |
| `posts[].user.username` | Threads handle of the account that authored the post. |
| `posts[].image_versions2.candidates` | Array of available image versions with their dimensions and CDN URLs. |

### Notes

- Returns up to 10 post results per request matching the provided query parameter.
- Set the optional trim parameter to true to strip lower-level metadata and receive a smaller response body.
- To retrieve all posts by a specific author discovered in search, use [scrapecreators/threads-user-posts](/apis/scrapecreators/threads-user-posts), or retrieve a full single thread with [scrapecreators/threads-post](/apis/scrapecreators/threads-post).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/threads-search-posts.json`](../../../catalog/models/scrapecreators/threads-search-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/threads-search-posts
