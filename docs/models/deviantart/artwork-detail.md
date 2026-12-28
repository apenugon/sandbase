# DeviantArt Artwork Details API: pricing, parameters and code examples

`deviantart/artwork-detail` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fartwork-detail#inspect)

**Price:** $0.003605 per run in this example (actual price may vary) · **Modes:** sync

Get detailed metadata, media links, artist information, and engagement counts for a DeviantArt artwork using its web address.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003605)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fartwork-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fartwork-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/artwork-detail", "url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/artwork-detail', {'url': 'https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deviantart/artwork-detail", {
  "url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704"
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
	result, err := c.Run(ctx, "deviantart/artwork-detail", sandbase.Params{
		"url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deviantart/artwork-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A DeviantArt artwork link such as https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704 (the page address contains /art/). Other forms are rejected before any charge.  |

## Details

This endpoint retrieves submission data for a single DeviantArt post. Returned data includes image dimensions, direct media links, artist profile details, content maturity ratings, and metrics such as views and favorites. The request requires a valid DeviantArt artwork URL containing '/art/' in the path.

### Use cases

- Extract image URLs and dimension specifications for digital asset indexing.
- Monitor engagement metrics such as view, favorite, and comment counts on specific pieces.
- Filter visual content into databases according to maturity ratings and tags.
- Retrieve artist usernames and profile URLs for creator discovery tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/artwork-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A DeviantArt artwork link such as https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704 (the page address contains /art/). Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "artwork_detail",
  "platform": "deviantart",
  "results": {
    "author_url": "https://www.deviantart.com/yuumei",
    "author_username": "yuumei",
    "collected_at": "2026-12-27T09:03:28+00:00",
    "comment_count": 20,
    "content_rating": "nonadult",
    "download_count": 15,
    "height": 1095,
    "id": "1322836704",
    "image_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/454c2ed9-5cc2-484f-8449-167203bd7623/dlvkzc0-39f6cc21-7be0-450a-9b2f-b7fcff50fbc7.jpg/v1/fill/w_730...",
    "like_count": 458,
    "platform": "deviantart",
    "published_at": "2026-04-17T11:27:35-07:00",
    "tags": [
      "magic"
    ],
    "thumbnail_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/454c2ed9-5cc2-484f-8449-167203bd7623/dlvkzc0-39f6cc21-7be0-450a-9b2f-b7fcff50fbc7.jpg/v1/fit/w_300,...",
    "title": "Star Projector Kickstarter now live!",
    "url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704",
    "view_count": 91033,
    "width": 730
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier of the submission. |
| `results.title` | Title assigned to the artwork. |
| `results.author_username` | Username of the artist who posted the piece. |
| `results.image_url` | Direct URL to the full-size image file. |
| `results.content_rating` | Maturity classification flag, returned as nonadult or adult. |
| `results.tags[]` | Tag keyword attached to the artwork post. |
| `results.view_count` | Total view count accumulated by the submission. |
| `results.like_count` | Total number of favorites or likes recorded for the piece. |

### Notes

- The input url must be a valid DeviantArt page link containing '/art/' in the address.
- Optional properties such as the description and author avatar URL only appear when visible on the source page.
- Image width and height represent the pixel dimensions of the main visual asset.

### Pricing

$0.003605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/artwork-detail.json`](../../../catalog/models/deviantart/artwork-detail.json) · Store page: https://www.sandbase.ai/model/deviantart/artwork-detail
