# Pinterest Similar Pins by Image Search API: pricing, parameters and code examples

`pinterest/image-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fimage-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Pinterest pins that visually match an input image or cropped region. Returns pin details including image links, external source URLs, engagement counts, and dimensions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fimage-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fimage-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/image-search", "image_url": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=600"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/image-search', {'image_url': 'https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=600'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/image-search", {
  "image_url": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=600"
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
	result, err := c.Run(ctx, "pinterest/image-search", sandbase.Params{
		"image_url": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=600",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/image-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `crop_h` | string |  | Optional: height of the crop box as a fraction of the image height, 0 to 1 (to the bottom edge when left out). crop_y + crop_h must not exceed 1.  |
| `crop_w` | string |  | Optional: width of the crop box as a fraction of the image width, 0 to 1 (to the right edge when left out). crop_x + crop_w must not exceed 1.  |
| `crop_x` | string |  | Optional, to search only part of the image: left edge of the crop box as a fraction of the image width, 0 to 1 (0 when left out).  |
| `crop_y` | string |  | Optional: top edge of the crop box as a fraction of the image height, 0 to 1 (0 when left out).  |
| `image_url` | string | yes | A direct link to the image (http:// or https://). The image must be readable at that address; a link behind hotlink protection or a redirect returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint performs reverse image searches on Pinterest to discover visually similar pins. It accepts a publicly accessible direct image URL along with optional crop boundary fractions to isolate specific image areas. The response provides matching pin metadata, including URLs, descriptions, repin counts, and pagination tokens.

### Use cases

- Find product listings and retailer sources that match a specific photo.
- Identify original creators or context for circulating visual assets.
- Discover alternative aesthetic pins matching a specific cropped subject within a larger photograph.
- Track visual mentions and repostings of catalog imagery across Pinterest.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/image-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"image_url": "https://images.unsplash.com/photo-1567538096630-e0c55bd6374c?w=600"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `image_url` | string | Yes | A direct link to the image (http:// or https://). The image must be readable at that address; a link behind hotlink protection or a redirect returns an empty result. |
| `crop_h` | string | No | Optional: height of the crop box as a fraction of the image height, 0 to 1 (to the bottom edge when left out). crop_y + crop_h must not exceed 1. |
| `crop_w` | string | No | Optional: width of the crop box as a fraction of the image width, 0 to 1 (to the right edge when left out). crop_x + crop_w must not exceed 1. |
| `crop_x` | string | No | Optional, to search only part of the image: left edge of the crop box as a fraction of the image width, 0 to 1 (0 when left out). |
| `crop_y` | string | No | Optional: top edge of the crop box as a fraction of the image height, 0 to 1 (0 when left out). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "image_search",
  "count": 19,
  "next_page_token": "pt1.IaZSiYt2wgxDQJYav0vXdQWLpkfAEI8M8AttXXgcazrd6KURHnTBTOjIVQkuDqLled5Wn-QTcj2kk7kOq_9VEepsJJehVt7OttDSDx_0O_hkDsyY3UyTimlawt1KSpmjhQs9Zf40xZ-H-caulYt10lO8-...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:15:42+00:00",
      "comment_count": 0,
      "external_link": "https://unsplash.com/photos/feijc-nqWKM",
      "height": 901,
      "id": "1080863979300451610",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/eb/99/5c/eb995cd1a2870ee3ab4ce9314ea56fc3.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/eb/99/5c/eb995cd1a2870ee3ab4ce9314ea56fc3.jpg"
      ],
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2023-04-11T00:54:00+00:00",
      "rank": 1,
      "repin_count": 19,
      "source_domain": "unsplash.com",
      "text": "yellow chair photo – Free Furniture Image on Unsplash",
      "url": "https://www.pinterest.com/pin/1080863979300451610/",
      "width": 600
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The internal operation performed, such as image_search. |
| `count` | The total number of pin matches returned in the current response. |
| `next_page_token` | The cursor token to pass in subsequent requests to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional matching results are available beyond the current page. |
| `results[].id` | The unique identifier of the matched Pinterest pin. |
| `results[].url` | The direct web address of the pin on Pinterest. |
| `results[].external_link` | The outbound destination link associated with the pin. |
| `results[].repin_count` | The number of times the pin has been saved or repinned. |
| `results[].text` | The description or text caption accompanying the pin. |
| `results[].image_url` | The direct URL to the primary image hosted on Pinterest. |

### Notes

- The image_url must point directly to an accessible image; hotlink-protected links or redirects return empty results.
- Crop coordinates crop_x, crop_y, crop_w, and crop_h are decimal fractions from 0 to 1, where crop_x + crop_w and crop_y + crop_h must not exceed 1.
- Pagination uses next_page_token, which must be passed into page_token on subsequent calls alongside identical search parameters.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/image-search.json`](../../../catalog/models/pinterest/image-search.json) · Store page: https://www.sandbase.ai/model/pinterest/image-search
