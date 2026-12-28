# Pinterest User Saved Pins API: pricing, parameters and code examples

`pinterest/user-saved-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-saved-pins#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve pins saved by a specific Pinterest user profile. Provide a username to fetch pin details, board associations, media links, and engagement counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-saved-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-saved-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-saved-pins", "username": "bhg"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-saved-pins', {'username': 'bhg'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-saved-pins", {
  "username": "bhg"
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
	result, err := c.Run(ctx, "pinterest/user-saved-pins", sandbase.Params{
		"username": "bhg",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/user-saved-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The username from the profile link pinterest.com/<username>/, with or without a leading @.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns a paginated list of pins saved by a given Pinterest account. You provide the profile username and an optional pagination token. The response delivers full pin metadata, including associated boards, source URLs, titles, descriptions, and media assets.

### Use cases

- Monitor visual curation patterns and topic interests for specific creator accounts.
- Collect external links and domains referenced across an account's saved items.
- Track engagement metrics like repins and reaction counts on curated pins over time.
- Archive high-resolution image URLs and descriptions saved by a target profile.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-saved-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "bhg"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The username from the profile link pinterest.com/<username>/, with or without a leading @. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_saved_pins",
  "count": 25,
  "next_page_token": "pt1.gfX2Rq5jK0jZt_mwLNGXzGhP2usq30t0HcIHTO8g5EYas-5KG7ZcqgLpJimVLXOKBwGyG1pAbsRf_RXlNbiTZaSkWpgu9rQvTbYPJObJ5fikhMrmwDU9AeLSVHYxQLM828WMuGHcsh5-rYU6F2mEtpIHu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "Do Pine Needles Really Make Your Soil More Acidic? Here’s What Actually Happens",
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/dc/db/ab/dcdbabbba3cbf862112575b69ae233e7.jpg",
      "author_id": "56787782709805180",
      "author_is_verified": true,
      "author_name": "Better Homes and Gardens",
      "author_url": "https://www.pinterest.com/bhg/",
      "author_username": "bhg",
      "board_id": "56787713990347343",
      "board_name": "Gardening Tips & Trends",
      "board_url": "https://www.pinterest.com/bhg/gardening-tips-trends/",
      "collected_at": "2026-12-27T18:15:06+00:00",
      "dominant_color": "#746d3f",
      "external_link": "https://www.bhg.com/mulching-with-pine-needles-12262830?utm_campaign=bhg_6b3152284a6bd90001fc1625&utm_content=verticalimage&utm_medium=social&utm_source=pint...",
      "has_shop_product": false,
      "height": 1501,
      "id": "56787645306219928",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/41/7f/9d/417f9d5ad45c13b3974834bbcbdef245.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/41/7f/9d/417f9d5ad45c13b3974834bbcbdef245.jpg"
      ],
      "is_ad": false,
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2026-12-27T18:00:09+00:00",
      "rank": 1,
      "reaction_count": 0,
      "repin_count": 1,
      "save_count": 1,
      "source_domain": "bhg.com",
      "text": "Find out whether pine needle mulch increases soil acidity and the benefits of using pine needles for mulch in your garden.",
      "thread_id": "4159488250794375168",
      "title": "Do Pine Needles Really Make Your Soil More Acidic? Here’s What Actually Happens",
      "url": "https://www.pinterest.com/pin/56787645306219928/",
      "width": 1000
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of pins returned in the current response page. |
| `next_page_token` | Token used to retrieve the next page of saved pins. |
| `pagination.has_more` | Boolean flag indicating whether more pages of pins are available. |
| `results[].id` | Unique numeric identifier of the pin. |
| `results[].title` | Headline title of the saved pin. |
| `results[].text` | Descriptive text or caption accompanying the pin. |
| `results[].board_name` | Name of the board where the pin is organized. |
| `results[].image_url` | Direct URL to the primary image file for the pin. |
| `results[].external_link` | Outbound link attached to the pin pointing to the original web page. |
| `results[].repin_count` | Total count of times other accounts have saved or repinned the pin. |

### Notes

- The username parameter accepts handle strings with or without a leading '@' symbol.
- Pagination uses the next_page_token from the prior result set passed into page_token on subsequent requests.
- The results array returns empty when the account has no saved pins or when the profile is inaccessible.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-saved-pins.json`](../../../catalog/models/pinterest/user-saved-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/user-saved-pins
