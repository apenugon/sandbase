# Flickr Photo and Video Search API: pricing, parameters and code examples

`flickr/search` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fsearch#inspect)

**Price:** $0.036–$0.18 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Flickr photos and videos matching a query keyword. Returns media URLs, titles, author details, and timestamp metadata.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.036 |
| limit=10 | 0.036 |
| limit=50 | 0.18 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/search", "keyword": "street photography"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/search', {'keyword': 'street photography'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/search", {
  "keyword": "street photography"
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
	result, err := c.Run(ctx, "flickr/search", sandbase.Params{
		"keyword": "street photography",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts photos and videos in search (defaults to relevance) and user_posts (defaults to date-posted-desc). Supported values include relevance, interestingness-desc, interestingness-asc, date-posted-desc, date-posted-asc,…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. default `10`; range 1–50 |
| `keyword` | string | yes | Specifies the search term for photos or videos in the search action. The returned media scope is controlled by media_type, and this parameter does not perform exact author display name lookups.  |
| `media_type` | string |  | Filters media scope with allowed values: photos (photos only), videos (videos only), or all (all media). Defaults to photos in search and all in user_posts. This parameter controls query filtering and does not…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint searches Flickr for public photos and videos matching a specified text query. It accepts keywords alongside filters for media format, result counts, and sort order. Each result includes author IDs, direct media links, titles, and both capture and upload timestamps.

### Use cases

- Find reference images and photography examples matching specific themes or locations.
- Track public media uploads tagged with particular brand or event keywords.
- Collect photographic datasets sorted by upload date or community interestingness.
- Retrieve direct image URLs and author attribution details for media galleries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "street photography"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the search term for photos or videos in the search action. The returned media scope is controlled by media_type, and this parameter does not perform exact author display name lookups. |
| `media_type` | string | No | Filters media scope with allowed values: photos (photos only), videos (videos only), or all (all media). Defaults to photos in search and all in user_posts. This parameter controls query filtering and does not determine whether raw source files are downloaded. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts photos and videos in search (defaults to relevance) and user_posts (defaults to date-posted-desc). Supported values include relevance, interestingness-desc, interestingness-asc, date-posted-desc, date-posted-asc, date-taken-desc, and date-taken-asc. Upload dates (date-posted) and capture dates (date-taken) represent distinct attributes and cannot be used interchangeably. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 10,
  "next_page_token": "pt1.klkl2UKfYf1bzRQQ3m7mNSr5BivtIeztY8cb3aEI47SlxUtdykcVGK_VV9qqREIffcMm7w2PN-vUa9-EnNrYlULApKQHd9xJ5MTXanmwhBD-qLoMOp7CmCYnmaiZBC76iaStNjqe5ZDIqUlwAm-C4x890...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "flickr",
  "results": [
    {
      "author_id": "123025242@N04",
      "author_name": "franciscolopezmoliner",
      "id": "51730545222",
      "image_url": "https://live.staticflickr.com/65535/51730545222_bed1df6c9f_b.jpg",
      "media_type": "image",
      "platform": "flickr",
      "posted_at": "2021-12-07T16:53:34+00:00",
      "taken_at": "2020-09-24T12:22:46",
      "title": "Street Photography Mataró",
      "url": "https://www.flickr.com/photos/123025242@N04/51730545222/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of items returned in the current response page. |
| `next_page_token` | Opaque cursor string used to retrieve the next page of search results. |
| `pagination.has_more` | Boolean indicating whether additional result pages are available. |
| `results[].id` | Unique identifier for the Flickr media item. |
| `results[].author_id` | Unique account identifier of the Flickr user who posted the item. |
| `results[].author_name` | Display name or username of the media author. |
| `results[].title` | Title assigned to the photo or video. |
| `results[].image_url` | Direct URL pointing to the hosted image file. |
| `results[].posted_at` | Timestamp indicating when the item was uploaded to Flickr. |
| `results[].taken_at` | Timestamp recorded when the photo or video was captured. |

### Notes

- The limit parameter accepts an integer between 1 and 50, defaulting to 10.
- The media_type parameter filters results by photos, videos, or all media types.
- Pagination uses next_page_token, which remains valid for 24 hours and is absent on the final page.
- Sorting options include relevance, interestingness, upload date (date-posted), and capture date (date-taken).

### Pricing

$0.036 per block of 10 rows: the default 10 rows cost $0.036, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/search.json`](../../../catalog/models/flickr/search.json) · Store page: https://www.sandbase.ai/model/flickr/search
