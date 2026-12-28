# Pinterest Account Original Pins API: pricing, parameters and code examples

`pinterest/user-created-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-created-pins#inspect)

**Price:** $0.003583 per run in this example (actual price may vary) · **Modes:** sync

List original Pins attributed to a specific Pinterest profile using an account username. Returns media links, engagement counts, product details, and board information.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-created-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-created-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-created-pins", "username": "pinterest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-created-pins', {'username': 'pinterest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-created-pins", {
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
	result, err := c.Run(ctx, "pinterest/user-created-pins", sandbase.Params{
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

Same call via the path form: `POST /v1/api/pinterest/user-created-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The username from the profile link pinterest.com/<username>/, with or without a leading @. Only the Created tab comes back; for every Pin on the profile use user_saved_pins.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint retrieves Pins displayed under the original uploads section of a Pinterest profile. It requires a Pinterest username, accepted with or without a leading symbol, and an optional pagination token for subsequent pages. Each record includes metadata such as titles, media dimensions, engagement metrics, and source URLs.

### Use cases

- Extract video and image assets uploaded directly by a specific brand account.
- Track repin and save metrics for original content attributed to an influencer.
- Audit linked destination domains and shop product URLs attached to a user's Pins.
- Monitor content formatting and dimensions used across an organization's visual campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-created-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pinterest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The username from the profile link pinterest.com/<username>/, with or without a leading @. Only the Created tab comes back; for every Pin on the profile use user_saved_pins. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_created_pins",
  "count": 15,
  "next_page_token": "pt1.PyA20NiHpRpCGDIh-vd0diL0hT6InMceRbSjjz7EY6WHKdP4b1a5jMW3Xt0nrqMSEKbOgPc-cbauyNTfa_o8psA4OfKRR4i-KW_kNiMBQNPIdjpsvIGbVFga0Hlpxf0VQD-gZJeWFbwwvG4lv7PtffX73...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "a woman is writing on a book with a pen",
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/1c/b5/61/1cb561c8e7b9c709f78d110a4b5f0863.jpg",
      "author_id": "424605208526455283",
      "author_is_verified": true,
      "author_name": "Pinterest",
      "author_url": "https://www.pinterest.com/pinterest/",
      "author_username": "pinterest",
      "author_website_domain": "pinterest.com",
      "board_id": "424605139808070499",
      "board_name": "(Me)dia Mindfulness",
      "board_url": "https://www.pinterest.com/pinterest/media-mindfulness/",
      "collected_at": "2026-12-27T18:15:51+00:00",
      "comment_count": 0,
      "dominant_color": "#7a5e54",
      "duration_sec": 9.88,
      "duration_seconds": 9.88,
      "external_link": "http://pinterest.com/",
      "has_shop_product": true,
      "height": 1080,
      "id": "424605071145711021",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/e7/a2/45/e7a24502f763ecbc839213320cd50db6.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/e7/a2/45/e7a24502f763ecbc839213320cd50db6.jpg"
      ],
      "is_ad": false,
      "is_in_stock": true,
      "is_repost": false,
      "link_title": "ZN Baseline",
      "media_type": "video",
      "platform": "pinterest",
      "posted_at": "2026-08-18T17:18:01+00:00",
      "price": {
        "currency": "USD",
        "value": 9.99
      },
      "product_id": "940dcd85-c7b5-4a1c-8f7a-d9e919d66d1e",
      "product_name": "ZN Baseline",
      "rank": 1,
      "reaction_count": 0,
      "repin_count": 1,
      "save_count": 1,
      "source_domain": "pinterest.com",
      "text": "ZN D'||(SELECT pg_sleep(4))::text||' desc",
      "thread_id": "3779621156790327360"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the Pin. |
| `results[].title` | Display title of the Pin. |
| `results[].media_type` | Format of the attached media, such as image or video. |
| `results[].image_url` | Direct URL to the primary image asset. |
| `results[].video_url` | Direct URL to the MP4 video file when available. |
| `results[].board_name` | Name of the board where the Pin is stored. |
| `results[].save_count` | Number of times users have saved this Pin. |
| `results[].price.value` | Listed numerical amount for Pins with attached shopping information. |
| `next_page_token` | Cursor string used to retrieve the next page of results. |

### Notes

- Pass the username with or without a leading '@' character.
- For pagination, pass the next_page_token string into page_token while keeping other parameters identical.
- Pins saved from other accounts are excluded, and recent uploads may experience a display delay.

### Pricing

$0.003583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-created-pins.json`](../../../catalog/models/pinterest/user-created-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/user-created-pins
