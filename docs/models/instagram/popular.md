# Instagram Popular Posts Search API: pricing, parameters and code examples

`instagram/popular` · data API · Instagram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/instagram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=instagram%2Fpopular#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search popular Instagram posts and reels for a specific keyword. Returns captions, media links, play counts, creator profile details, and related search terms.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fpopular#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=instagram%2Fpopular#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "instagram/popular", "keyword": "austin magasiva"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('instagram/popular', {'keyword': 'austin magasiva'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("instagram/popular", {
  "keyword": "austin magasiva"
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
	result, err := c.Run(ctx, "instagram/popular", sandbase.Params{
		"keyword": "austin magasiva",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/instagram/popular` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Parameter defines the keyword used to find popular posts on Instagram.  |
| `next_page_token` | string |  | Parameter defines the next page token. It is used for retrieving the next page results. The next page token can be found in the SerpApi JSON response: serpapi_pagination -> next_page_token. **When using this token, you…  |

## Details

This API retrieves trending and popular Instagram posts matching a search keyword. It requires a search query string and accepts an optional token to paginate through additional results. Responses include video and image URLs, post captions, play counts, author profile data, and related keywords.

### Use cases

- Monitor trending reels and captions linked to specific public figures, brands, or topics.
- Evaluate creator reach and performance by inspecting play counts across top search results.
- Discover related search terms to expand topical research across Instagram.
- Collect media URLs and shortcodes for content cataloging and archival.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/instagram/popular" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "austin magasiva"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Parameter defines the keyword used to find popular posts on Instagram. |
| `next_page_token` | string | No | Parameter defines the next page token. It is used for retrieving the next page results. The next page token can be found in the SerpApi JSON response: serpapi_pagination -> next_page_token. **When using this token, you must use the same keyword you used to obtain the token.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "austin magasiva is a new zealand actor born in 1996 and part of the well-known Magasiva performing family. He is the son of robbie magasiva and has worked in...",
  "popular_results": [
    {
      "caption": "Happy birthday to the one and only my beautiful son Austin Magasiva he won’t see this because he’s no longer on social media. Thank you for coming into my wo...",
      "display_url": "https://scontent-atl3-2.cdninstagram.com/v/t51.75761-15/469911922_18472847398011539_1172141137127016005_n.jpg?stp=dst-jpg_e35_s640x640_tt6&_nc_cat=110&_nc_ma...",
      "id": "POLARIS_3520224065229772184",
      "link": "https://www.instagram.com/reel/DDaWSLpzVWY",
      "play_count": 41227,
      "position": 1,
      "serpapi_display_url": "https://serpapi.com/images/url/dskwznichVHtjqIwFE32XdZ_aEuBlkmaid-rw3wwKg7-abCtgEJhbVGHR92nWaIPMDf3JCc5Jzc55_771c-MqfXTYKB5pYxUxkpMgSy7z4XKlTZJek7KPq_KwWVgXN...",
      "shortcode": "DDaWSLpzVWY",
      "user": {
        "id": "17841400346145577",
        "is_verified": true,
        "link": "https://www.instagram.com/robbiemagasiva",
        "profile_pic_url": "https://scontent-atl3-2.cdninstagram.com/v/t51.82787-19/914365822_18646168855011539_5355979887413928925_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=111&_nc_map=ur...",
        "serpapi_instagram_profile_link": "https://serpapi.com/search.json?engine=instagram_profile&profile_id=robbiemagasiva",
        "serpapi_profile_pic_url": "https://serpapi.com/images/url/L2npHnichVHbjqJAEE32X9Y3lO6mG5iks-HiOI7oBAWG4aUjDQMqNCjtBT91v2YZ_YCtVOWcpCqnUnX-_tqVUrbdy2TS8UbIXEhlKyukwDHPxE50cluctvWYN_XkMp...",
        "username": "robbiemagasiva"
      },
      "video_versions": [
        "https://scontent-atl3-2.cdninstagram.com/o1/v/t2/f2/m367/AQORNojLGNioehUEpdR4SE6WjghnWXM4xbqohzQyzymwA7O2DpHDHgyYFJL73mhuB69h1oBqCTa--PIqQr2ZI4aM3XiiQTnn5jod..."
      ]
    }
  ],
  "related_keywords": [
    {
      "keyword": "austin",
      "link": "https://www.instagram.com/popular/austin",
      "serpapi_instagram_popular_link": "https://serpapi.com/search.json?engine=instagram_popular&keyword=austin"
    }
  ],
  "search_metadata": {
    "created_at": "2026-12-27 18:34:06 UTC",
    "id": "6b315a1e57be58ea98582100",
    "instagram_popular_url": "https://www.instagram.com/popular/austin+magasiva",
    "json_endpoint": "https://serpapi.com/searches/3Sp7hgFcROfNPEmxW6Gj1aXzrMTqv4RhiYTgLkLmN7Y/6b315a1e57be58ea98582100.json",
    "markdown_endpoint": "https://serpapi.com/searches/3Sp7hgFcROfNPEmxW6Gj1aXzrMTqv4RhiYTgLkLmN7Y/6b315a1e57be58ea98582100.md",
    "prettify_html_file": "https://serpapi.com/searches/3Sp7hgFcROfNPEmxW6Gj1aXzrMTqv4RhiYTgLkLmN7Y/6b315a1e57be58ea98582100.prettify",
    "processed_at": "2026-12-27 18:34:06 UTC",
    "raw_html_file": "https://serpapi.com/searches/3Sp7hgFcROfNPEmxW6Gj1aXzrMTqv4RhiYTgLkLmN7Y/6b315a1e57be58ea98582100.html",
    "status": "Success",
    "total_time_taken": 0.84
  },
  "search_parameters": {
    "engine": "instagram_popular",
    "keyword": "austin magasiva"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `description` | Text summary describing the topic or person associated with the search keyword. |
| `popular_results[].id` | Unique platform identifier for the post. |
| `popular_results[].caption` | Text caption associated with the post or reel. |
| `popular_results[].link` | Direct URL to the post on Instagram. |
| `popular_results[].play_count` | Total view count recorded for the reel or video. |
| `popular_results[].user.username` | Handle of the account that posted the content. |
| `popular_results[].user.is_verified` | Boolean indicating whether the creator account holds verification status. |
| `popular_results[].video_versions[]` | Direct video stream URLs available for the post. |
| `related_keywords[].keyword` | Suggested related search term provided by the platform. |

### Notes

- The keyword parameter is required for every search request.
- To retrieve subsequent pages, provide next_page_token while retaining the identical keyword used in the original request.
- The play_count field is specific to video content and may be absent on standard image posts.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/instagram/popular.json`](../../../catalog/models/instagram/popular.json) · Store page: https://www.sandbase.ai/model/instagram/popular
