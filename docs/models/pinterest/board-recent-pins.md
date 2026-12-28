# Pinterest Board Latest Pins API: pricing, parameters and code examples

`pinterest/board-recent-pins` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fboard-recent-pins#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

List recent pins from a Pinterest board using a board URL or path.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-recent-pins#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-recent-pins#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/board-recent-pins", "url": "https://www.pinterest.com/pinterest/official-news/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/board-recent-pins', {'url': 'https://www.pinterest.com/pinterest/official-news/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/board-recent-pins", {
  "url": "https://www.pinterest.com/pinterest/official-news/"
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
	result, err := c.Run(ctx, "pinterest/board-recent-pins", sandbase.Params{
		"url": "https://www.pinterest.com/pinterest/official-news/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/board-recent-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too. Returns up to the 50 newest Pins, in one call.  |

## Details

This endpoint returns up to 50 of the newest pins on a specific Pinterest board. It accepts a full Pinterest board URL or a relative path as input. Output records include pin captions, media URLs, author metadata, and engagement statistics.

### Use cases

- Track newly pinned content and visual assets across competitor boards.
- Monitor engagement metrics such as saves and repins on specific brand boards.
- Extract pin image URLs and external destination links for visual research.
- Archive recent board posts, descriptions, and author information.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/board-recent-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pinterest/official-news/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A board link, https://www.pinterest.com/<username>/<board>/; a relative path works too. Returns up to the 50 newest Pins, in one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_recent_pins",
  "count": 49,
  "platform": "pinterest",
  "results": [
    {
      "author_avatar_url": "https://i.pinimg.com/60x60_RS/1c/b5/61/1cb561c8e7b9c709f78d110a4b5f0863.jpg",
      "author_follower_count": 6278067,
      "author_id": "424605208526455283",
      "author_name": "Pinterest",
      "author_url": "https://www.pinterest.com/pinterest/",
      "author_username": "pinterest",
      "board_id": "424605139806979476",
      "board_name": "Official news",
      "board_url": "https://www.pinterest.com/pinterest/official-news/",
      "collected_at": "2026-12-27T18:15:14+00:00",
      "dominant_color": "#aa9e96",
      "external_link": "https://www.pinterest.com/today/best/ideas-in-every-shape-and-size/113552/?utm_campaign=Consumer_InclusiveTech_Pinterest_US_Hero_972023&amp;utm_source=Pinterest",
      "id": "424605071136961057",
      "image_url": "https://i.pinimg.com/originals/dc/59/c7/dc59c78056607f0250deb7611d387731.jpg",
      "image_urls": [
        "https://i.pinimg.com/originals/dc/59/c7/dc59c78056607f0250deb7611d387731.jpg"
      ],
      "media_type": "image",
      "platform": "pinterest",
      "rank": 1,
      "repin_count": 55,
      "save_count": 58,
      "source_domain": "pinterest.com",
      "text": "Your favorite plus-size fashion tastemakers helped Pinterest develop new tech that champions diversity. Now you'll see more body shapes, sizes and skin tones...",
      "url": "https://www.pinterest.com/pin/424605071136961057/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of pins returned in the response. |
| `results[].id` | The unique identifier of the pin. |
| `results[].text` | The caption or description text associated with the pin. |
| `results[].image_url` | The direct URL to the primary image for the pin. |
| `results[].save_count` | The number of times users have saved the pin. |
| `results[].repin_count` | The number of times the pin has been repinned. |
| `results[].board_name` | The display name of the board containing the pin. |
| `results[].author_username` | The username of the Pinterest account that owns the board. |

### Notes

- Accepts either a full board URL or a relative board path.
- Returns up to 50 of the newest pins in a single request.
- Results contain engagement counts and direct links to pin media.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/board-recent-pins.json`](../../../catalog/models/pinterest/board-recent-pins.json) · Store page: https://www.sandbase.ai/model/pinterest/board-recent-pins
