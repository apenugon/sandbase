# DeviantArt Creator Gallery API: pricing, parameters and code examples

`deviantart/user-gallery` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fuser-gallery#inspect)

**Price:** $0.216 per run in this example (actual price may vary) · **Modes:** sync

List artwork submissions from a DeviantArt creator's public gallery using a username or profile URL. Returns up to 60 items per page sorted in reverse chronological order with image URLs and dimensions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.216 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.216)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fuser-gallery#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fuser-gallery#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/user-gallery", "username": "yuumei"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/user-gallery', {'username': 'yuumei'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deviantart/user-gallery", {
  "username": "yuumei"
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
	result, err := c.Run(ctx, "deviantart/user-gallery", sandbase.Params{
		"username": "yuumei",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deviantart/user-gallery` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A DeviantArt username such as yuumei, or a profile link such as https://www.deviantart.com/yuumei. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns public gallery items from a specified DeviantArt creator, ordered from newest to oldest. Requests require a DeviantArt username or profile URL. Pagination tokens allow sequential traversal through pages of up to 60 items each.

### Use cases

- Index an artist's complete portfolio history for an external creative archive.
- Track newly posted visual items and artwork descriptions from followed illustrators.
- Extract image URLs and pixel dimensions for dataset curation.
- Audit maturity ratings across an artist's public collection.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/user-gallery" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "yuumei"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A DeviantArt username such as yuumei, or a profile link such as https://www.deviantart.com/yuumei. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_gallery",
  "count": 60,
  "next_page_token": "pt1.97ZEdP8mqH8WWRb9xmA7TjisDt2mtiTMSkwLngDOF_A-aG8SssBp_E5-o3obds9VrIuLgewGw5RUZI9a1-tO8cDQ-IDLf2zkzWs2nH5HuAYxDNNh9_j5fnB6SMAsN7KcLTKJWKObFDMN_pRdDuZSxtnPI...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "deviantart",
  "results": [
    {
      "author_avatar_url": "https://a.deviantart.net/avatars/y/u/yuumei.jpg?6",
      "author_url": "https://www.deviantart.com/yuumei",
      "author_username": "yuumei",
      "collected_at": "2026-12-27T09:03:26+00:00",
      "content_rating": "nonadult",
      "description": "The long awaited Star Projector and Star Lanterns Kickstarter is finally live! Get your stars here Kickstarter.com/projects/yuumei/star-projector-and-lantern...",
      "height": 1095,
      "id": "1322836704",
      "image_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/454c2ed9-5cc2-484f-8449-167203bd7623/dlvkzc0-39f6cc21-7be0-450a-9b2f-b7fcff50fbc7.jpg/v1/fill/w_730...",
      "platform": "deviantart",
      "published_at": "2026-04-17T18:27:35+00:00",
      "rank": 1,
      "tags": [],
      "thumbnail_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/454c2ed9-5cc2-484f-8449-167203bd7623/dlvkzc0-39f6cc21-7be0-450a-9b2f-b7fcff50fbc7.jpg/v1/fill/w_133...",
      "title": "Star Projector Kickstarter now live!",
      "url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704",
      "width": 730
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the artwork item. |
| `results[].title` | The title assigned to the artwork. |
| `results[].url` | Direct web link to the artwork submission page on DeviantArt. |
| `results[].content_rating` | Maturity classification indicating nonadult or adult status. |
| `results[].image_url` | Direct URL pointing to the hosted artwork image file. |
| `results[].width` | Width of the artwork image in pixels. |
| `results[].height` | Height of the artwork image in pixels. |
| `results[].rank` | Position index of the artwork in the response list, starting at 1. |
| `next_page_token` | Pagination token to pass into subsequent requests for the next batch of results. |

### Notes

- Accepts either a DeviantArt username string or a full profile URL.
- Returns up to 60 submissions per page sorted from newest to oldest.
- Pass next_page_token into page_token to fetch subsequent pages; the final page omits this token.

### Pricing

$0.216 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/user-gallery.json`](../../../catalog/models/deviantart/user-gallery.json) · Store page: https://www.sandbase.ai/model/deviantart/user-gallery
