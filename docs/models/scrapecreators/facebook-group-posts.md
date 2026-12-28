# ScrapeCreators Facebook Group Posts API: pricing, parameters and code examples

`scrapecreators/facebook-group-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/scrapecreators.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=scrapecreators%2Ffacebook-group-posts#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Fetches posts from a public Facebook group, limited to 3 posts per page due to API limitations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=scrapecreators%2Ffacebook-group-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=scrapecreators%2Ffacebook-group-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-group-posts", "url": "https://www.facebook.com/groups/naturephotography"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-group-posts', {'url': 'https://www.facebook.com/groups/naturephotography'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("scrapecreators/facebook-group-posts", {
  "url": "https://www.facebook.com/groups/naturephotography"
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
	result, err := c.Run(ctx, "scrapecreators/facebook-group-posts", sandbase.Params{
		"url": "https://www.facebook.com/groups/naturephotography",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-group-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | The URL of the group.  |
| `cursor` | string |  | The cursor to paginate to the next page.  |
| `sort_by` | string |  | How to sort the posts. Defaults to CHRONOLOGICAL.  |
| `group_id` | string |  | The ID of the group.  |

## Details

This API retrieves posts and engagement metrics from public Facebook groups using a group URL or group ID. It returns a paginated list of posts with author details, text content, media URLs, timestamps, and reaction counts. You can optionally sort results chronologically or by top posts.

### Use cases

- Tracking member discussions and recurring topics within niche community groups.
- Monitoring brand mentions and feedback across public industry forums.
- Extracting image links and post captions from public photography and hobby groups.
- Analyzing post frequency and reaction distributions in competitor-run communities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-group-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/groups/naturephotography"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | The URL of the group. |
| `group_id` | string | No | The ID of the group. |
| `sort_by` | string | No | How to sort the posts. Defaults to CHRONOLOGICAL. |
| `cursor` | string | No | The cursor to paginate to the next page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "AQHTOdEEIDYwyZcaIf8s7-_4Sa5S-mc47Z2lQjUpmg9P8j8jP7o9mQffAveIvmH43Fd4S02ibm-aDrhnJWDmnwUGsg:eyIwIjoxNzk3MjYzMjE5LCIxIjo3NjgyLCIzIjoxLCI0IjoxLCI1IjoyLCI2IjotMS...",
  "posts": [
    {
      "author": {
        "__typename": "User",
        "id": "100004409144372",
        "name": "Ayahe Azzira",
        "short_name": "Ayahe"
      },
      "commentCount": 0,
      "creation_time": "2026-07-27T02:56:30.000Z",
      "id": "2573154383121606",
      "image": "https://scontent-bos5-1.xx.fbcdn.net/v/t39.30808-6/758830787_3514594738697463_8972400827800752017_n.jpg?stp=dst-jpg_tt6&cstp=mx1080x821&ctp=s1080x821&_nc_cat...",
      "is_paid_partnership": null,
      "publishTime": 1785120990,
      "reactionCount": 0,
      "reaction_counts": {
        "anger": 0,
        "care": 0,
        "confused": 0,
        "haha": 0,
        "like": 0,
        "love": 0,
        "pride": 0,
        "sad": 0,
        "thankful": 0,
        "wow": 0
      },
      "shared_post_id": null,
      "shared_post_url": null,
      "text": null,
      "topComments": [],
      "url": "https://www.facebook.com/groups/aphotograph/permalink/2573154383121606/",
      "videoDetails": {},
      "videoViewCount": null
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `posts[].id` | Unique numeric string identifier for the Facebook group post. |
| `posts[].creation_time` | Post publication timestamp in ISO 8601 UTC format. |
| `posts[].publishTime` | Post publication timestamp in seconds since Unix epoch. |
| `posts[].author.name` | Full display name of the user who published the post. |
| `posts[].text` | Text content and hashtags in the post body, or null if no caption was provided. |
| `posts[].image` | Direct URL to the image attached to the post. |
| `posts[].reactionCount` | Total count of all user reactions on the post. |
| `posts[].reaction_counts.like` | Number of standard 'like' reactions received by the post. |
| `posts[].commentCount` | Total number of comments left on the post. |
| `cursor` | Opaque pagination token string to pass into the cursor parameter for the next page of results. |

### Notes

- Each page returns up to 3 posts; pass the returned cursor string into subsequent requests to fetch additional pages.
- Sort order can be controlled with the sort_by parameter, which defaults to CHRONOLOGICAL and accepts TOP_POSTS.
- To extract discussion threads on a specific post, pass the post URL to [scrapecreators/facebook-post-comments](/apis/scrapecreators/facebook-post-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-group-posts.json`](../../../catalog/models/scrapecreators/facebook-group-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-group-posts
