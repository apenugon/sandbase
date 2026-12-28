# Pinterest Board Suggested Pins API: pricing, parameters and code examples

`pinterest/board-recommendations` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fboard-recommendations#inspect)

**Price:** $0.026396 per run in this example (actual price may vary) · **Modes:** sync

List recommended pins suggested for a specific Pinterest board using its URL. Returns image URLs, engagement metrics, author profiles, and source links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.026396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.026396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-recommendations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-recommendations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/board-recommendations", "url": "https://www.pinterest.com/intdesmag/apartment-loft-design/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/board-recommendations', {'url': 'https://www.pinterest.com/intdesmag/apartment-loft-design/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/board-recommendations", {
  "url": "https://www.pinterest.com/intdesmag/apartment-loft-design/"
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
	result, err := c.Run(ctx, "pinterest/board-recommendations", sandbase.Params{
		"url": "https://www.pinterest.com/intdesmag/apartment-loft-design/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/board-recommendations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns Pinterest's recommended pins associated with a given board. It accepts a full Pinterest board URL or a relative path and returns relevant pins along with pagination cursors. Each pin includes image dimensions, save counts, author metadata, and linked websites.

### Use cases

- Discover content recommendations matching the theme of a specific board.
- Monitor related design and product trends across specific curation topics.
- Gather related image assets and external links for competitive visual research.
- Identify active creators and boards operating in the same aesthetic category.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/board-recommendations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/intdesmag/apartment-loft-design/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_recommendations",
  "count": 24,
  "next_page_token": "pt1.PapKC-qg4HikjFNgpw6jJBlDThwqsnjFV9whrzwL4zca3wErrkQCJcOjDROIvh46IESCh-tO1JEf8pCCnNYEvILkIuYNNHGBI5ugUbgNaCun8OaKw2-eXJArmx6xn1ze_yL9_09pFgABabs1vJvMLb2Hu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "an aerial view of a small house with solar panels on it's roof, surrounded by trees",
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/9b/77/a7/9b77a76f7a0bb6bccbffb5f39092e040.jpg",
      "author_id": "329044453933198135",
      "author_is_verified": false,
      "author_name": "yanina c",
      "author_url": "https://www.pinterest.com/yaninacarol/",
      "author_username": "yaninacarol",
      "board_id": "329044385213761632",
      "board_name": "Diseño y Decoración de Interiores",
      "board_url": "https://www.pinterest.com/yaninacarol/dise%C3%B1o-y-decoraci%C3%B3n-de-interiores/",
      "collected_at": "2026-12-27T18:16:06+00:00",
      "dominant_color": "#3e4029",
      "has_shop_product": false,
      "height": 766,
      "id": "e1_AfqPShwjLSqv69riXSMI-bwZKFNHuSGRerb_SCkHGr-KXvJmptpT",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/c4/48/34/c4483412039b93be697eaeee220707ae.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/c4/48/34/c4483412039b93be697eaeee220707ae.jpg"
      ],
      "is_ad": false,
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2015-12-05T14:53:57+00:00",
      "rank": 1,
      "reaction_count": 1,
      "reactions": {
        "1": 1
      },
      "repin_count": 12,
      "save_count": 12,
      "source_domain": "Uploaded by user",
      "thread_id": "4805313622110644968",
      "url": "https://www.pinterest.com/pin/e1_AfqPShwjLSqv69riXSMI-bwZKFNHuSGRerb_SCkHGr-KXvJmptpT/",
      "width": 750
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The recommendation action type returned by the platform. |
| `next_page_token` | Cursor string passed into subsequent requests to retrieve the next set of recommendations. |
| `pagination.has_more` | Indicates whether additional pages of recommended pins exist. |
| `results[].id` | Unique identifier for the suggested pin. |
| `results[].url` | Direct URL to the suggested pin on Pinterest. |
| `results[].image_url` | Primary image URL for the pin. |
| `results[].author_username` | Pinterest username of the account that pinned the content. |
| `results[].save_count` | Total number of times users saved this pin. |
| `results[].external_link` | Outbound website link associated with the pin. |
| `results[].dominant_color` | Hex code representing the primary color extracted from the pin image. |

### Notes

- The url parameter accepts either a full board URL (https://www.pinterest.com/<username>/<board>/) or a relative path.
- Omit page_token on the initial request, then pass next_page_token with identical parameters to retrieve subsequent pages.
- Each page retrieved counts as an individual request.

### Pricing

$0.026396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/board-recommendations.json`](../../../catalog/models/pinterest/board-recommendations.json) · Store page: https://www.sandbase.ai/model/pinterest/board-recommendations
