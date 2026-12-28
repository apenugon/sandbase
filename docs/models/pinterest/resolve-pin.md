# Pinterest Pin ID from Encrypted ID API: pricing, parameters and code examples

`pinterest/resolve-pin` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fresolve-pin#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up standard numeric Pin IDs and direct Pin links using an encrypted identifier, author username, and image URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fresolve-pin#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fresolve-pin#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/resolve-pin", "url": "e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU", "image_url": "https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png", "username": "dk0ta"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/resolve-pin', {'url': 'e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU', 'image_url': 'https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png', 'username': 'dk0ta'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/resolve-pin", {
  "url": "e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU",
  "image_url": "https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png",
  "username": "dk0ta"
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
	result, err := c.Run(ctx, "pinterest/resolve-pin", sandbase.Params{
		"url": "e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU",
		"image_url": "https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png",
		"username": "dk0ta",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/resolve-pin` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | An e1_ ID from a list row (the id in search, board_pins, section_pins, product_search or similar_pins results), or the /pin/e1_.../ link built from it.  |
| `username` | string | yes | Required: that row's author_username.  |
| `board_url` | string |  | That row's board_url; optional. When given, the Pin is looked for on that board first, which is faster.  |
| `image_url` | string | yes | Required: the first entry of that row's image_urls (for a video Pin, its thumbnail_url).  |

## Details

This endpoint resolves an encrypted Pinterest identifier into a standard numeric Pin ID and canonical pin link. It requires the encrypted ID or its URL, the author username, and the primary image or video thumbnail URL. Providing an optional board URL accelerates the search by checking that board first.

### Use cases

- Convert encrypted identifiers obtained from search results into canonical Pin IDs.
- Obtain direct web URLs for Pins retrieved through board feeds or similar Pin lists.
- Normalize Pin data structures across search and recommendation datasets.
- Map encrypted video and product Pin tokens to standard numeric platform identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/resolve-pin" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU", "image_url": "https://i.pinimg.com/originals/9d/8a/f6/9d8af61d52465124a6651bda6533600b.png", "username": "dk0ta"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | An e1_ ID from a list row (the id in search, board_pins, section_pins, product_search or similar_pins results), or the /pin/e1_.../ link built from it. |
| `image_url` | string | Yes | Required: the first entry of that row's image_urls (for a video Pin, its thumbnail_url). |
| `username` | string | Yes | Required: that row's author_username. |
| `board_url` | string | No | That row's board_url; optional. When given, the Pin is looked for on that board first, which is faster. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "resolve_pin",
  "platform": "pinterest",
  "results": {
    "collected_at": "2026-12-27T18:17:18+00:00",
    "encrypted_id": "e1_AfqPShwGiXxxLND-0p9WqR2MC0wyWujf6_iWHUum0mX5b6H0dmU",
    "pin_id": "91197961198730849",
    "platform": "pinterest",
    "url": "https://www.pinterest.com/pin/91197961198730849/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The resolution action performed by the endpoint. |
| `platform` | The name of the target platform. |
| `results.collected_at` | The timestamp when the Pin resolution completed, in ISO 8601 format. |
| `results.encrypted_id` | The original encrypted identifier submitted in the request. |
| `results.pin_id` | The canonical numeric Pin identifier. |
| `results.platform` | The platform associated with the resolved result. |
| `results.url` | The canonical web URL of the resolved Pin. |

### Notes

- The url parameter accepts either an e1_ identifier string or a full /pin/e1_.../ URL.
- For video Pins, provide the video thumbnail URL in the image_url field.
- Supplying board_url speeds up the lookup by checking that specific board first.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/resolve-pin.json`](../../../catalog/models/pinterest/resolve-pin.json) · Store page: https://www.sandbase.ai/model/pinterest/resolve-pin
