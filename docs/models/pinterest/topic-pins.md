# Pinterest Topic Pins API: pricing, parameters and code examples

`pinterest/topic-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ftopic-pins#inspect)

**Price:** $0.036 per run in this example (actual price may vary) · **Modes:** sync

List pins associated with a specific Pinterest topic using a topic ID or topic URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.036 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftopic-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ftopic-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/topic-pins", "topic_id": "918530398158"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/topic-pins', {'topic_id': '918530398158'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/topic-pins", {
  "topic_id": "918530398158"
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
	result, err := c.Run(ctx, "pinterest/topic-pins", sandbase.Params{
		"topic_id": "918530398158",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/topic-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `topic_id` | string | yes | A numeric topic ID, or a topic page link https://www.pinterest.com/ideas/<name>/<ID>/.  |

## Details

This endpoint returns pins grouped under a chosen Pinterest topic. It requires either a numeric topic identifier or a direct Pinterest topic page link. The response supplies item details, author and board profiles, media dimensions, and engagement metrics.

### Use cases

- Analyze high-engagement imagery and recurring themes within a specific interest category.
- Monitor top-performing content and saves across niche Pinterest subjects.
- Extract external referral links and website domains tied to curated category pins.
- Gather creative assets and board associations for visual trend research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/topic-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"topic_id": "918530398158"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `topic_id` | string | Yes | A numeric topic ID, or a topic page link https://www.pinterest.com/ideas/<name>/<ID>/. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "topic_pins",
  "count": 70,
  "platform": "pinterest",
  "results": [
    {
      "alt_text": "Different kinds of Japanese food images.",
      "author_avatar_url": "https://i.pinimg.com/140x140_RS/5f/de/a0/5fdea097573c51274fe6d4cb3ee6d2b2.jpg",
      "author_follower_count": 445,
      "author_id": "2814955925537380",
      "author_is_verified": false,
      "author_name": "Juno Vareed",
      "author_url": "https://www.pinterest.com/junov/",
      "author_username": "junov",
      "board_id": "2814887206512362",
      "board_name": "food world",
      "board_url": "https://www.pinterest.com/junov/food-world/",
      "collected_at": "2026-12-27T18:15:19+00:00",
      "comment_count": 0,
      "creator_id": "659707182824085374",
      "creator_name": "Restaurant Clicks | Food and  Recipe Ideas",
      "creator_username": "restaurantclicks",
      "dominant_color": "#f3eaee",
      "external_link": "https://restaurantclicks.com/food/popular-japanese-food/",
      "has_shop_product": false,
      "height": 1533,
      "id": "2814818513046132",
      "image_count": 1,
      "image_url": "https://i.pinimg.com/originals/3a/02/ad/3a02ada096cb4b949d2f897d26ab82ae.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/3a/02/ad/3a02ada096cb4b949d2f897d26ab82ae.jpg"
      ],
      "is_ad": false,
      "is_comments_disabled": false,
      "is_repost": true,
      "link_site_name": "Restaurant Clicks",
      "link_title": "Dango",
      "media_type": "image",
      "platform": "pinterest",
      "posted_at": "2026-04-15T08:01:23+00:00",
      "product_rating": 1,
      "product_review_count": 1,
      "rank": 1,
      "reaction_count": 975,
      "reactions": {
        "1": 975
      },
      "repin_count": 1373,
      "save_count": 7994,
      "share_count": 74
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of pin items returned in the response list. |
| `results[].id` | The unique identifier of the pin. |
| `results[].title` | The title of the pin. |
| `results[].text` | The descriptive text or caption accompanying the pin. |
| `results[].author_username` | The username of the Pinterest account that saved or posted the pin. |
| `results[].board_name` | The name of the board containing the pin. |
| `results[].image_url` | The direct URL to the primary image asset. |
| `results[].save_count` | The total number of times users saved the pin. |
| `results[].external_link` | The destination URL linked to the pin. |

### Notes

- Accepts either a raw numeric string ID or a complete URL in the format https://www.pinterest.com/ideas/<name>/<ID>/.
- Returns engagement metrics including counts for saves, repins, reactions, and comments.
- Pagination tokens or offsets are not defined in the input schema.

### Pricing

$0.036 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/topic-pins.json`](../../../catalog/models/pinterest/topic-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/topic-pins
