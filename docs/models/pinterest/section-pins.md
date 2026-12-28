# Pinterest Board Section Pins API: pricing, parameters and code examples

`pinterest/section-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fsection-pins#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List pins located within a specific Pinterest board section using its section ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fsection-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fsection-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/section-pins", "section_id": "4029117239085725504"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/section-pins', {'section_id': '4029117239085725504'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/section-pins", {
  "section_id": "4029117239085725504"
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
	result, err := c.Run(ctx, "pinterest/section-pins", sandbase.Params{
		"section_id": "4029117239085725504",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/section-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |
| `section_id` | string | yes | The id of a board_sections row.  |

## Details

This endpoint returns the pins organized inside a Pinterest board section, complete with image links, text captions, and engagement metrics. It requires a valid section ID and returns metadata alongside pagination information.

### Use cases

- Extract media assets and titles from categorized board sections for asset libraries.
- Monitor save counts and reaction totals for pins organized in curated sections.
- Inspect commercial pins to track external shopping links and in-stock statuses.
- Archive creator profiles and source domains linked to pins in targeted sections.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/section-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"section_id": "4029117239085725504"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `section_id` | string | Yes | The id of a board_sections row. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "section_pins",
  "count": 2,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "Sweet, festive, and made for Christmas! 🍬 Glamnetic Mint To Be press on nails feature shimmering ruby red nails, candy cane-inspired red and white swirls, de...",
      "author_avatar_url": "https://i.pinimg.com/75x75_RS/1c/b5/61/1cb561c8e7b9c709f78d110a4b5f0863.jpg",
      "author_id": "424605208526455283",
      "author_is_verified": true,
      "author_name": "Pinterest",
      "author_url": "https://www.pinterest.com/pinterest/",
      "author_username": "pinterest",
      "author_website_domain": "pinterest.com",
      "board_id": "424605139808130646",
      "board_name": "Easy and chic holiday nail ideas",
      "board_url": "https://www.pinterest.com/pinterest/easy-and-chic-holiday-nail-ideas/",
      "collected_at": "2026-12-27T18:15:11+00:00",
      "comment_count": 2,
      "creator_id": "713468903375946352",
      "creator_name": "GLAMNETIC",
      "creator_username": "GLAMNETIC",
      "dominant_color": "#bdbfbe",
      "external_link": "https://www.glamnetic.com/collections/glam-for-the-holidays-collection",
      "has_shop_product": true,
      "height": 900,
      "id": "424605071146328377",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/1f/6d/1f/1f6d1fdbcf85c86ad11d474c62d0004a.png",
      "image_urls": [
        "https://i.pinimg.com/originals/1f/6d/1f/1f6d1fdbcf85c86ad11d474c62d0004a.png"
      ],
      "is_ad": false,
      "is_in_stock": true,
      "is_repost": true,
      "link_site_name": "glamnetic",
      "media_type": "image",
      "platform": "pinterest",
      "rank": 1,
      "reaction_count": 9,
      "reactions": {
        "1": 9
      },
      "repin_count": 280,
      "save_count": 280,
      "source_domain": "glamnetic.com",
      "text": "Sweet, festive, and made for Christmas! 🍬 Glamnetic Mint To Be press on nails feature shimmering ruby red nails, candy cane-inspired red and white swirls, de...",
      "thread_id": "4026553805336585600",
      "title": "Candy Cane Christmas Nails ❤️ Red & White Holiday Nail Art | Glamnetic Mint To Be",
      "url": "https://www.pinterest.com/pin/424605071146328377/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the pin. |
| `results[].title` | Title of the pin. |
| `results[].image_url` | Direct URL to the main image asset of the pin. |
| `results[].repin_count` | Total count of times the pin has been saved or repinned. |
| `results[].reaction_count` | Total number of user reactions recorded on the pin. |
| `results[].external_link` | Outbound URL associated with the pin or product. |
| `results[].board_id` | Identifier of the parent board containing the section. |
| `results[].creator_name` | Display name of the original content creator. |
| `pagination.has_more` | Boolean indicating whether additional pages of results exist. |
| `next_page_token` | Token to pass in subsequent requests to load the next page. |

### Notes

- Supply the section_id parameter as a string representing the board section identifier.
- Leave page_token empty for the first request, then supply the next_page_token from the previous response to fetch subsequent items.
- When next_page_token is null and pagination.has_more is false, the end of the section list has been reached.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/section-pins.json`](../../../catalog/models/pinterest/section-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/section-pins
