# Pinterest Related Pins API: pricing, parameters and code examples

`pinterest/related-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Frelated-pins#inspect)

**Price:** $0.002876 per run in this example (actual price may vary) · **Modes:** sync

Get Pins related to a target Pin using its URL or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002876 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002876)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Frelated-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Frelated-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/related-pins", "url": "https://www.pinterest.com/pin/101190322939501450/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/related-pins', {'url': 'https://www.pinterest.com/pin/101190322939501450/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/related-pins", {
  "url": "https://www.pinterest.com/pin/101190322939501450/"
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
	result, err := c.Run(ctx, "pinterest/related-pins", sandbase.Params{
		"url": "https://www.pinterest.com/pin/101190322939501450/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/related-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The Pin: a Pin link with a numeric ID (/pin/<number>/) or the numeric ID. e1_ IDs are not accepted; turn them into numeric IDs with resolve_pin.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns a list of related Pins for a specified Pinterest Pin. Provide a Pin URL containing a numeric ID or pass the numeric ID directly. Output includes Pin metadata, author details, board information, media URLs, and save metrics.

### Use cases

- Discover visually or thematically similar content based on an existing Pin.
- Expand product research by finding related items grouped on user boards.
- Analyze engagement levels and save counts across clusters of related Pins.
- Feed recommendation engines with content visually aligned to a seed image.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/related-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pin/101190322939501450/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The Pin: a Pin link with a numeric ID (/pin/<number>/) or the numeric ID. e1_ IDs are not accepted; turn them into numeric IDs with resolve_pin. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "related_pins",
  "count": 12,
  "next_page_token": "pt1.S1pFt7qAZ_7RuD3BO6TCBCFMxyVjJtvBgLmAWoGRsMTnHfYq6953m36KskqT8xEGenhoj3bnGuaMsN873704QxaOHGQymzIcMD0z63SmdZY1ijaVGTwEe12NTyyA0k_ql6bIpsIBmuqOfyTlF9pFIwsei...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/c0/d3/62/c0d3628a0257817e6cad03a1620ea12a.jpg",
      "author_id": "1085578822587606556",
      "author_is_verified": false,
      "author_name": "user",
      "author_url": "https://www.pinterest.com/gmal268/",
      "author_username": "gmal268",
      "board_id": "1085578753869575283",
      "board_name": "Pins by you",
      "board_url": "https://www.pinterest.com/gmal268/_quick_creates/",
      "collected_at": "2026-12-27T18:15:43+00:00",
      "dominant_color": "#acb5c8",
      "has_shop_product": false,
      "height": 1024,
      "id": "1085578685202358199",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/42/76/e5/4276e5b14fbd2f6364ded08040c48e74.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/42/76/e5/4276e5b14fbd2f6364ded08040c48e74.jpg"
      ],
      "is_ad": false,
      "is_comments_disabled": false,
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2025-12-15T13:29:07+00:00",
      "rank": 1,
      "repin_count": 162,
      "save_count": 162,
      "source_domain": "Uploaded by user",
      "thread_id": "3065980772718204544",
      "url": "https://www.pinterest.com/pin/1085578685202358199/",
      "width": 576
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The numeric identifier of the related Pin. |
| `results[].url` | The web address of the related Pin on Pinterest. |
| `results[].author_username` | The username of the Pinterest account that uploaded or saved the Pin. |
| `results[].board_name` | The name of the board where the Pin is saved. |
| `results[].image_url` | The direct URL of the primary image asset. |
| `results[].save_count` | The total number of times users have saved the Pin. |
| `results[].dominant_color` | The hex color code representing the dominant tone of the image. |
| `next_page_token` | The cursor string to provide in subsequent requests to load the next page. |
| `pagination.has_more` | A boolean indicating if further pages of related Pins exist. |

### Notes

- Provide either a numeric Pin ID or a Pin URL containing the numeric ID.
- IDs prefixed with e1_ are not accepted directly and must be resolved to numeric IDs first.
- Paginate by copying next_page_token into the page_token parameter while keeping the url parameter unchanged.

### Pricing

$0.002876 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/related-pins.json`](../../../catalog/models/pinterest/related-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/related-pins
