# Pinterest Idea Pins by User API: pricing, parameters and code examples

`pinterest/user-story-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-story-pins#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Lists Idea Pins published by a specific Pinterest user handle with engagement counts, media URLs, and linked boards.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-story-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-story-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-story-pins", "username": "sephora"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-story-pins', {'username': 'sephora'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-story-pins", {
  "username": "sephora"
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
	result, err := c.Run(ctx, "pinterest/user-story-pins", sandbase.Params{
		"username": "sephora",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/user-story-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns Idea Pins from a target Pinterest user profile. It takes a Pinterest username and provides post details, image links, board affiliations, and reaction metrics. It also supports cursor pagination for retrieving older posts.

### Use cases

- Track story and idea pin performance metrics for competitor accounts.
- Archive multimedia assets and outbound product links associated with brand profiles.
- Monitor engagement statistics such as repins, reactions, and saves across user campaigns.
- Map Idea Pins to their respective Pinterest boards and external product destinations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-story-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "sephora"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_story_pins",
  "count": 15,
  "next_page_token": "pt1.TJmD_CVV6xK27uVJSXOXKwk8kdeajyDY0gIOP39KACmIb7PUo6vGqu144zAZ3WngosEOD9lFomCpX7_9fYsvJ14QR5P1-eh02YbDpW8rShbJdKVLuDAfKpv86A40ax7tNTjW8YNLHnLdU6JteR7C2eZPt...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/88/20/0a/88200abdce42bf6ad8f36dd62760d1c9.jpg",
      "author_id": "98938660472228604",
      "author_is_verified": true,
      "author_name": "Sephora",
      "author_url": "https://www.pinterest.com/sephora/",
      "author_username": "sephora",
      "board_id": "98938591753250062",
      "board_name": "Interactive Collages Nov 26",
      "board_url": "https://www.pinterest.com/sephora/interactive-collages-nov-26/",
      "collected_at": "2026-12-27T18:15:56+00:00",
      "dominant_color": "#ffffff",
      "external_link": "https://www.sephora.com/ca/fr/product/sol-de-janeiro-cheirosa-91-intense-floral-gourmand-perfume-mist-P527252",
      "has_shop_product": true,
      "height": 1500,
      "id": "98938523062473922",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/97/41/e9/9741e93b183d8fdad3422eb9f9118077.png",
      "image_urls": [
        "https://i.pinimg.com/originals/97/41/e9/9741e93b183d8fdad3422eb9f9118077.png"
      ],
      "is_ad": false,
      "is_in_stock": true,
      "is_repost": false,
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2026-12-03T14:10:54+00:00",
      "rank": 1,
      "reaction_count": 1,
      "reactions": {
        "1": 1
      },
      "repin_count": 2,
      "save_count": 2,
      "source_domain": "sephora.com",
      "text": "Brume parfumée florale et gourmande Cheirosa 91 Intense",
      "thread_id": "4111403553456057216",
      "title": "Sol de Janeiro",
      "url": "https://www.pinterest.com/pin/98938523062473922/",
      "width": 1000
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the pin. |
| `results[].title` | Title or headline assigned to the Idea Pin. |
| `results[].text` | Description or caption text associated with the pin. |
| `results[].image_url` | Direct URL to the primary image asset of the pin. |
| `results[].board_name` | Name of the board where the pin is saved. |
| `results[].external_link` | Destination web address linked to the pin, if available. |
| `results[].reaction_count` | Total count of user reactions on the pin. |
| `results[].save_count` | Total number of times the pin has been saved or repinned. |
| `results[].posted_at` | Timestamp indicating when the pin was posted, in ISO 8601 format. |
| `next_page_token` | Token used to retrieve the next page of results. |

### Notes

- Pass the username handle with or without the leading '@' symbol, avoiding full profile URLs.
- Omit page_token on the initial call, then use the returned next_page_token to navigate subsequent pages.
- Each page retrieved counts as an independent API call.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-story-pins.json`](../../../catalog/models/pinterest/user-story-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/user-story-pins
