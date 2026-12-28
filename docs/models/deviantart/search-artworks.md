# DeviantArt Artwork Search API: pricing, parameters and code examples

`deviantart/search-artworks` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fsearch-artworks#inspect)

**Price:** $0.216 per run in this example (actual price may vary) · **Modes:** sync

Search DeviantArt artworks by keyword to retrieve image links, metadata, and artist profiles. Returns up to 60 ranked results per page.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.216 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.216)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fsearch-artworks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fsearch-artworks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/search-artworks", "keyword": "cyberpunk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/search-artworks', {'keyword': 'cyberpunk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deviantart/search-artworks", {
  "keyword": "cyberpunk"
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
	result, err := c.Run(ctx, "deviantart/search-artworks", sandbase.Params{
		"keyword": "cyberpunk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deviantart/search-artworks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search words for DeviantArt artworks, such as cyberpunk or landscape.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint retrieves DeviantArt artworks matching a specified search query. Each entry includes image dimensions, direct image links, creator details, and maturity ratings. It requires a search keyword and accepts an optional pagination token for retrieving further pages.

### Use cases

- Find illustration references and concept art based on specific themes or styles.
- Track art submissions across particular genres or subject categories.
- Discover artists on DeviantArt specializing in specific art mediums.
- Build image feeds matching user-entered search queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/search-artworks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "cyberpunk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words for DeviantArt artworks, such as cyberpunk or landscape. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_artworks",
  "count": 60,
  "next_page_token": "pt1.9-eVzVSntk9UU2028WuxTKhM_5RossWb3fTcSiTej4Q9m3swy9tKUHE3bFgYvgARAX1yv1lWOhIVHGynwqsQUFJyL0yUWTWGbnN71exJV9kRkXDKI7vFilEBDb_Gef3-kxsdxs-w-jlmgwjYayRLyYZ_4...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "deviantart",
  "results": [
    {
      "author_avatar_url": "https://a.deviantart.net/avatars/k/h/khius.png?6",
      "author_url": "https://www.deviantart.com/KHIUS",
      "author_username": "KHIUS",
      "collected_at": "2026-12-27T09:03:27+00:00",
      "content_rating": "nonadult",
      "height": 663,
      "id": "1423568692",
      "image_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/u/430f78f5-85f2-4fe7-a800-84b0379dde92/unw19.png/v1/fill/w_1206,h_663,q_70,strp/mist_by_khius_dnjk0ms...",
      "platform": "deviantart",
      "published_at": "2026-12-19T21:46:33+00:00",
      "rank": 1,
      "tags": [],
      "thumbnail_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/u/430f78f5-85f2-4fe7-a800-84b0379dde92/unw19.png/v1/fill/w_300,h_165,q_70,strp/mist_by_khius_dnjk0ms-...",
      "title": "mist",
      "url": "https://www.deviantart.com/khius/art/mist-1423568692",
      "width": 1206
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the artwork on DeviantArt. |
| `results[].title` | Title of the artwork. |
| `results[].author_username` | Username of the artist who uploaded the piece. |
| `results[].author_url` | Web address of the artist's DeviantArt profile. |
| `results[].image_url` | Direct link to the full-size image file. |
| `results[].thumbnail_url` | Direct link to the thumbnail preview of the image. |
| `results[].content_rating` | Maturity classification indicating whether the content is nonadult or adult. |
| `results[].rank` | Search ranking position of the artwork starting from 1. |
| `next_page_token` | Token string used to fetch the subsequent page of results. |

### Notes

- Each request yields up to 60 artwork records per page.
- Leave out page_token on the first search, then provide the received next_page_token value to access the next page.
- Tags as well as view, favorite, comment, and download statistics are empty here and require an artwork detail lookup.
- The next_page_token attribute is omitted when reaching the final page of results.

### Pricing

$0.216 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/search-artworks.json`](../../../catalog/models/deviantart/search-artworks.json) · Store page: https://www.sandbase.ai/model/deviantart/search-artworks
