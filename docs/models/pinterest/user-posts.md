# Pinterest User Posts API: pricing, parameters and code examples

`pinterest/user-posts` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-posts#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve pins posted by a specified Pinterest profile using their username handle. Returns media links, engagement metrics, board details, and associated product information.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=50 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-posts", "username": "pinterest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-posts', {'username': 'pinterest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-posts", {
  "username": "pinterest"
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
	result, err := c.Run(ctx, "pinterest/user-posts", sandbase.Params{
		"username": "pinterest",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. default `20`; range 1–50 |
| `username` | string | yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns a list of pins associated with a specific Pinterest profile. It delivers details on images, save counts, board assignments, and external product links. Requests require a valid user handle and support cursor-based pagination.

### Use cases

- Track pin activity and content themes from specific brand or creator accounts.
- Collect engagement metrics such as saves and reactions across recent posts.
- Extract linked product data and destination URLs for retail catalog analysis.
- Archive image assets and layout dimensions for visual portfolio audits.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pinterest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 19,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "pinterest",
  "results": [
    {
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/1c/b5/61/1cb561c8e7b9c709f78d110a4b5f0863.jpg",
      "author_id": "424605208526455283",
      "author_is_verified": true,
      "author_name": "Pinterest",
      "author_url": "https://www.pinterest.com/pinterest/",
      "author_username": "pinterest",
      "board_id": "424605139808130666",
      "board_name": "Gifts for him on sale",
      "board_url": "https://www.pinterest.com/pinterest/gifts-for-him-on-sale/",
      "collected_at": "2026-12-27T18:14:47+00:00",
      "dominant_color": "#b0b8d7",
      "external_link": "https://www.levis.com/US/en_US/accessories/men/woven-boxer-briefs-3-pack/p/0046L0133",
      "has_shop_product": true,
      "height": 1760,
      "id": "424605071146468183",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/bc/5b/36/bc5b36d81ed19b9fb100fdbf92b7c7d7.webp",
      "image_urls": [
        "https://i.pinimg.com/originals/bc/5b/36/bc5b36d81ed19b9fb100fdbf92b7c7d7.webp"
      ],
      "is_ad": false,
      "is_in_stock": true,
      "is_repost": true,
      "link_site_name": "levi.com",
      "link_title": "Woven Boxer Briefs (3-Pack)",
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2026-12-02T03:16:20+00:00",
      "price": {
        "currency": "USD",
        "value": 24.98
      },
      "product_id": "8f1bf012-65ce-45e3-9c9a-03487cd84a58",
      "product_name": "Woven Boxer Briefs (3-Pack)",
      "rank": 1,
      "reaction_count": 0,
      "repin_count": 33,
      "save_count": 33,
      "source_domain": "levis.com",
      "text": "About this Style These Loose Woven Boxer Briefs are made from comfortable, breathable 100% cotton and feature a loose, classic fit and elasticized waistband....",
      "thread_id": "3999401011118055296",
      "title": "Woven Boxer Briefs (3-Pack)",
      "url": "https://www.pinterest.com/pin/424605071146468183/",
      "width": 1760
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the pin. |
| `results[].title` | Title of the pin. |
| `results[].board_name` | Name of the board containing the pin. |
| `results[].image_url` | Direct URL for the primary pin image. |
| `results[].save_count` | Number of times users saved or repinned the post. |
| `results[].external_link` | Destination URL associated with the pin. |
| `results[].price.value` | Monetary value listed for shoppable product pins. |
| `next_page_token` | Token to fetch the next set of results, or null on the final page. |

### Notes

- Provide the user handle with or without a leading '@' symbol; full profile URLs are not accepted.
- The limit parameter controls the number of results returned per request, accepting values between 1 and 50 with a default of 20.
- Pass next_page_token into page_token to retrieve subsequent pages; tokens expire after 24 hours.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-posts.json`](../../../catalog/models/pinterest/user-posts.json) · Store page: https://www.sandbase.ai/model/pinterest/user-posts
