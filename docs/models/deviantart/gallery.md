# DeviantArt Artist Gallery API: pricing, parameters and code examples

`deviantart/gallery` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fgallery#inspect)

**Price:** $0.002084–$0.008336 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List gallery artworks from a DeviantArt profile with image URLs, metadata, and post dates using an artist username.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=30 | 0.002084 |
| limit=100 | 0.008336 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fgallery#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fgallery#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/gallery", "username": "pixelbypixel"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/gallery', {'username': 'pixelbypixel'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deviantart/gallery", {
  "username": "pixelbypixel"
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
	result, err := c.Run(ctx, "deviantart/gallery", sandbase.Params{
		"username": "pixelbypixel",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deviantart/gallery` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. default `30`; range 1–100 |
| `category` | string |  | Filters artwork discovery across actions using any_category, digital_art, traditional_art, photography, fan_art, literature, film_animation, or designs. Applies strictly to individual deviation items and does not…  |
| `username` | string | yes | The DeviantArt artist username as it appears after deviantart.com/ in the profile URL, without an @ symbol, domain name, or path. gallery returns the artist's works and profile returns the artist's public profile.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves artwork items from an artist's public DeviantArt gallery. It requires a username and accepts optional category filters and pagination options. Each record contains image links, titles, descriptions, and author information.

### Use cases

- Index an illustrator's portfolio items into an external archive.
- Track new artwork additions from specific digital artists over time.
- Display deviation images and descriptions inside an art collection feed.
- Extract artwork links and metadata for offline cataloging.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/gallery" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pixelbypixel"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The DeviantArt artist username as it appears after deviantart.com/ in the profile URL, without an @ symbol, domain name, or path. gallery returns the artist's works and profile returns the artist's public profile. |
| `category` | string | No | Filters artwork discovery across actions using any_category, digital_art, traditional_art, photography, fan_art, literature, film_animation, or designs. Applies strictly to individual deviation items and does not guarantee complete portfolio representation for a creator. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "gallery",
  "count": 7,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "deviantart",
  "results": [
    {
      "author_avatar_url": "https://a.deviantart.net/avatars/p/i/pixelbypixel.jpg?4",
      "author_name": "pixelbypixel",
      "author_url": "https://www.deviantart.com/pixelbypixel",
      "author_username": "pixelbypixel",
      "id": "78857324",
      "image_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/af35a3c0-bf41-499d-8ce4-0d2c31e4a857/d1ay6p8-c8af927c-364b-4927-a77f-f6feca4afec0.jpg?token=eyJ0eXA...",
      "platform": "deviantart",
      "posted_at": "2008-03-02T01:28:04.000Z",
      "text": "a bliss of innocence...",
      "thumbnail_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/af35a3c0-bf41-499d-8ce4-0d2c31e4a857/d1ay6p8-c8af927c-364b-4927-a77f-f6feca4afec0.jpg/v1/fit/w_300,...",
      "title": "NoE",
      "url": "https://www.deviantart.com/pixelbypixel/art/NoE-78857324"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of items returned in the current response. |
| `next_page_token` | Token used to retrieve the subsequent page of gallery items, or null when at the end. |
| `results[].id` | Unique identifier of the artwork deviation. |
| `results[].title` | Title of the artwork. |
| `results[].author_username` | DeviantArt handle of the artist. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the artwork was posted. |
| `results[].image_url` | Direct URL to the primary image file. |
| `results[].thumbnail_url` | Direct URL to a scaled thumbnail image. |
| `results[].url` | Web address for the deviation page on DeviantArt. |
| `results[].text` | Artist description and caption text accompanying the artwork. |

### Notes

- Provide the artist username without an @ symbol, domain name, or URL path.
- Pagination requires passing the exact next_page_token from the previous response with all other parameters unchanged.
- The limit parameter accepts integer values from 1 to 100, defaulting to 30.
- Optional category filtering supports any_category, digital_art, traditional_art, photography, fan_art, literature, film_animation, or designs.

### Pricing

$0.002084 per block of 30 rows: the default 30 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/gallery.json`](../../../catalog/models/deviantart/gallery.json) · Store page: https://www.sandbase.ai/model/deviantart/gallery
