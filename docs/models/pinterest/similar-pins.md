# Pinterest Similar Pins API: pricing, parameters and code examples

`pinterest/similar-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fsimilar-pins#inspect)

**Price:** $0.048 per run in this example (actual price may vary) · **Modes:** sync

Get visually and contextually similar Pinterest pins based on an existing pin URL or identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.048 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fsimilar-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fsimilar-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/similar-pins", "url": "https://www.pinterest.com/pin/1151162354796154673/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/similar-pins', {'url': 'https://www.pinterest.com/pin/1151162354796154673/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/similar-pins", {
  "url": "https://www.pinterest.com/pin/1151162354796154673/"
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
	result, err := c.Run(ctx, "pinterest/similar-pins", sandbase.Params{
		"url": "https://www.pinterest.com/pin/1151162354796154673/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/similar-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The Pin to match: a Pin link with a numeric ID (/pin/<number>/), the numeric ID, or an e1_ ID from a list row. With an e1_ ID, also pass that row's image_url and username.  |
| `username` | string |  | Required when url is an e1_ ID: that row's author_username.  |
| `board_url` | string |  | Optional when url is an e1_ ID: that row's board_url, so the Pin is looked for on that board first, which is faster.  |
| `image_url` | string |  | Required when url is an e1_ ID: the first entry of that row's image_urls (for a video Pin, its thumbnail_url).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns a list of related pins that match the visual and thematic content of a target pin. It accepts a standard pin URL, a numeric pin ID, or an internal e1_ ID along with its associated metadata. Responses include pin metrics, media URLs, author profiles, and optional product details.

### Use cases

- Find visually related products and decor concepts inspired by a reference pin.
- Track engagement metrics across clusters of contextually similar pins.
- Discover alternative board placements and creators posting related imagery.
- Extract e-commerce links and product availability for matching items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/similar-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pin/1151162354796154673/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The Pin to match: a Pin link with a numeric ID (/pin/<number>/), the numeric ID, or an e1_ ID from a list row. With an e1_ ID, also pass that row's image_url and username. |
| `board_url` | string | No | Optional when url is an e1_ ID: that row's board_url, so the Pin is looked for on that board first, which is faster. |
| `image_url` | string | No | Required when url is an e1_ ID: the first entry of that row's image_urls (for a video Pin, its thumbnail_url). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |
| `username` | string | No | Required when url is an e1_ ID: that row's author_username. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "similar_pins",
  "count": 23,
  "next_page_token": "pt1.8jSi9q0A75PQOZohbMbETpYqJcbXKjg5eh3e00xQkHNwVfiXGRTs-tSCg3Lpmv_VH3s0iIo3YtSF8mNuvUzhgKesHfyP1EspqtG7JSyu6fNPDb-5D0h5D10MK7aFXD8fZjlKTF91Co1H8knbkGTc19aeT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "a living room filled with lots of shelves covered in pictures and plants on top of them",
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/3b/f0/7c/3bf07c282aadd25179d565510a5fcb74.jpg",
      "author_follower_count": 233,
      "author_id": "91198098612684937",
      "author_is_verified": false,
      "author_name": "Dakota Myers",
      "author_url": "https://www.pinterest.com/dk0ta/",
      "author_username": "dk0ta",
      "board_id": "91198029893660846",
      "board_name": "Master bedroom",
      "board_url": "https://www.pinterest.com/dk0ta/master-bedroom/",
      "collected_at": "2026-12-27T18:15:00+00:00",
      "comment_count": 0,
      "dominant_color": "#d2d0cd",
      "external_link": "https://www.everydayinspo.com/bedroom-wall-collage-tips/",
      "has_shop_product": false,
      "height": 1344,
      "id": "e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png",
      "image_urls": [
        "https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png"
      ],
      "is_ad": false,
      "is_comments_disabled": false,
      "is_repost": false,
      "link_site_name": "everydayinspo.com",
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2025-07-02T18:29:29+00:00",
      "rank": 1,
      "reaction_count": 1,
      "reactions": {
        "1": 1
      },
      "repin_count": 9,
      "save_count": 10,
      "share_count": 1,
      "source_domain": "everydayinspo.com",
      "text": "A Guide for a Stunning Bedroom Wall Collage – Everyday Inspo",
      "thread_id": "5438975925926539689",
      "title": "A Guide for a Stunning Bedroom Wall Collage",
      "url": "https://www.pinterest.com/pin/e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU/",
      "width": 896
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of similar pin results returned in the current response batch. |
| `next_page_token` | The pagination token required to retrieve the subsequent page of similar pins. |
| `results[].id` | The unique identifier of the matching pin. |
| `results[].title` | The title text assigned to the matching pin. |
| `results[].image_url` | The direct URL to the primary image for the pin. |
| `results[].author_username` | The Pinterest username of the account that posted the pin. |
| `results[].save_count` | The total number of times the pin has been saved by users. |
| `results[].board_name` | The name of the Pinterest board where the pin is saved. |
| `results[].external_link` | The external outbound website link associated with the pin. |
| `results[].has_shop_product` | Indicates whether the pin is linked to a shoppable product catalog item. |

### Notes

- When passing an e1_ ID instead of a standard URL, the request also requires image_url and username.
- Supplying board_url alongside an e1_ ID speeds up retrieval by scanning that specific board first.
- To retrieve subsequent pages, supply the next_page_token value into the page_token parameter while keeping all original query inputs identical.

### Pricing

$0.048 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/similar-pins.json`](../../../catalog/models/pinterest/similar-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/similar-pins
