# Pinterest Shop Product Search API: pricing, parameters and code examples

`pinterest/shop-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fshop-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search shoppable product Pins from Pinterest's Window Shop by keyword. Returns product listings with merchant links, images, titles, and engagement counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fshop-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fshop-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/shop-search", "keyword": "living room"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/shop-search', {'keyword': 'living room'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/shop-search", {
  "keyword": "living room"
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
	result, err := c.Run(ctx, "pinterest/shop-search", sandbase.Params{
		"keyword": "living room",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/shop-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to search Pinterest's Window Shop for, up to 100 characters. Returns Pins you can buy from directly.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same. Each page is one call.  |

## Details

This API retrieves shoppable Pins from Pinterest's Window Shop based on a search query. It returns item descriptions, image assets, direct merchant URLs, and repin counts. Requests require a keyword and accept an optional page token for pagination.

### Use cases

- Track merchandise listings and retailers appearing across Pinterest Window Shop queries.
- Collect merchant product URLs and high-resolution catalog images for e-commerce competitive research.
- Monitor repin counts on shoppable Pins to gauge product interest.
- Analyze product titles and descriptions for catalog discovery trends.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/shop-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "living room"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to search Pinterest's Window Shop for, up to 100 characters. Returns Pins you can buy from directly. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same. Each page is one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_search",
  "count": 8,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "pinterest",
  "results": [
    {
      "collected_at": "2026-12-27T18:16:18+00:00",
      "comment_count": 0,
      "external_link": "https://www.potterybarn.com/products/pearce-3-piece-l-shaped-sectional-with-wedge/?pkey=cpearce-sofas-sectionals&isx=0.0.8900#opi2436689585",
      "height": 640,
      "id": "247557310753286300",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/17/0c/8f/170c8f45856eae5492e312876e04a96a.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/17/0c/8f/170c8f45856eae5492e312876e04a96a.jpg"
      ],
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2018-09-30T20:22:37+00:00",
      "rank": 1,
      "repin_count": 4,
      "source_domain": "potterybarn.com",
      "url": "https://www.pinterest.com/pin/247557310753286300/",
      "width": 640
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the Pin. |
| `results[].title` | Product title associated with the Pin. |
| `results[].text` | Description text for the listed product. |
| `results[].external_link` | Direct URL leading to the product on the merchant website. |
| `results[].source_domain` | Domain name of the retailer hosting the product. |
| `results[].image_url` | Direct URL to the main image of the Pin. |
| `results[].repin_count` | Number of times users saved or repinned the item. |
| `next_page_token` | Pagination token to pass in the next request to fetch the subsequent page of results. |

### Notes

- Keywords accept search strings up to 100 characters.
- Pagination uses next_page_token, which must be passed unchanged into page_token for subsequent calls.
- Author and board fields are omitted because results originate exclusively from Window Shop product listings.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/shop-search.json`](../../../catalog/models/pinterest/shop-search.json) · Store page: https://www.sandbase.ai/model/pinterest/shop-search
