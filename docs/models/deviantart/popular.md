# DeviantArt Popular Artwork API: pricing, parameters and code examples

`deviantart/popular` · data API · DeviantArt · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deviantart.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deviantart%2Fpopular#inspect)

**Price:** $0.002084–$0.008336 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List popular artwork and deviations from DeviantArt with optional category filtering. Returns deviation details, author metadata, and direct image links.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=30 | 0.002084 |
| limit=100 | 0.008336 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 30) * 1.0)) / 30.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fpopular#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deviantart%2Fpopular#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/popular"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('deviantart/popular', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("deviantart/popular", {});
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
	result, err := c.Run(ctx, "deviantart/popular", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/deviantart/popular` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. default `30`; range 1–100 |
| `category` | string |  | Filters artwork discovery across actions using any_category, digital_art, traditional_art, photography, fan_art, literature, film_animation, or designs. Applies strictly to individual deviation items and does not…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API returns popular deviations from DeviantArt, including artwork titles, image assets, descriptions, and artist profile details. Users can filter results by medium categories such as digital art, photography, or literature. Requests accept an optional category filter, a limit between 1 and 100 items, and a pagination token.

### Use cases

- Track trending art styles and subjects across various artistic categories.
- Display popular digital and traditional art feeds within external curation applications.
- Discover prominent artists and link directly to their DeviantArt profiles.
- Gather sample image assets and metadata for creative research or mood boards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/deviantart/popular" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Filters artwork discovery across actions using any_category, digital_art, traditional_art, photography, fan_art, literature, film_animation, or designs. Applies strictly to individual deviation items and does not guarantee complete portfolio representation for a creator. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 30). Billed per block of 30 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "popular",
  "count": 26,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "deviantart",
  "results": [
    {
      "author_avatar_url": "https://a.deviantart.net/avatars/l/m/lmk-008.jpg?12",
      "author_name": "LMK-008",
      "author_url": "https://www.deviantart.com/lmk-008",
      "author_username": "lmk-008",
      "id": "008",
      "image_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/a128359a-080b-4500-9fa9-98db8b060389/dgh0fci-7466ec3e-b4b0-45e0-9158-f3ead771dc6f.jpg/v1/fill/w_119...",
      "platform": "deviantart",
      "posted_at": "2023-11-21T01:48:49.000Z",
      "thumbnail_url": "https://images-wixmp-ed30a86b8c4ca887773594c2.wixmp.com/f/a128359a-080b-4500-9fa9-98db8b060389/dgh0fci-7466ec3e-b4b0-45e0-9158-f3ead771dc6f.jpg/v1/fit/w_300,...",
      "title": "Why did the car hit the tree?--Makima.",
      "url": "https://www.deviantart.com/lmk-008/art/Why-did-the-car-hit-the-tree---Makima.-996032178"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the deviation. |
| `results[].title` | Title of the artwork. |
| `results[].author_username` | Username of the artist on DeviantArt. |
| `results[].image_url` | Direct URL to the primary image file. |
| `results[].thumbnail_url` | Direct URL to the scaled thumbnail image. |
| `results[].posted_at` | Timestamp indicating when the deviation was posted, in ISO 8601 format. |
| `results[].url` | Web address of the artwork page on DeviantArt. |
| `pagination.has_more` | Boolean flag showing whether additional results are available. |
| `next_page_token` | Token passed to the next request to fetch the subsequent page of results. |

### Notes

- Use the category parameter to narrow results to options like digital_art, traditional_art, photography, fan_art, literature, film_animation, or designs.
- Pass the next_page_token value into subsequent requests to retrieve consecutive pages.
- The limit parameter controls how many items return per page, accepting values between 1 and 100 with a default of 30.

### Pricing

$0.002084 per block of 30 rows: the default 30 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/deviantart/popular.json`](../../../catalog/models/deviantart/popular.json) · Store page: https://www.sandbase.ai/model/deviantart/popular
