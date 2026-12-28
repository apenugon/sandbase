# Pinterest Board Details API: pricing, parameters and code examples

`pinterest/board-detail` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fboard-detail#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get metadata and statistics for a Pinterest board using its URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fboard-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/board-detail", "url": "https://www.pinterest.com/pinterest/official-news/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/board-detail', {'url': 'https://www.pinterest.com/pinterest/official-news/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/board-detail", {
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
	result, err := c.Run(ctx, "pinterest/board-detail", sandbase.Params{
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

Same call via the path form: `POST /v1/api/pinterest/board-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Specifies the target URL for Pinterest requests. The pin action accepts a pin URL containing /pin/NUMERIC_ID/, an e1_ id from search or board pin results, or the /pin/e1_.../ URL built from it. If no Pin matches an e1_…  |

## Details

Retrieve profile information and activity metrics for a specific Pinterest board. Provide a board URL to access details including total pins, follower counts, board name, description, and owner information.

### Use cases

- Track follower counts and total pin volume across competitor boards.
- Verify board ownership and public visibility status.
- Collect board cover images and descriptions for curation displays.
- Check whether a board allows collaborative contributions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/board-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/pinterest/official-news/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Specifies the target URL for Pinterest requests. The pin action accepts a pin URL containing /pin/NUMERIC_ID/, an e1_ id from search or board pin results, or the /pin/e1_.../ URL built from it. If no Pin matches an e1_ id, pin returns an empty result. board_detail requires a board link in the format /username/boardname/ (or its relative path). Board URLs cannot be used in place of pin URLs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_detail",
  "platform": "pinterest",
  "results": {
    "cover_image_url": "https://i.pinimg.com/474x/15/e3/b1/15e3b17f9d7fc968276788a0c7fccb70.jpg",
    "description": "Get the inside scoop on Pinterest news. Be the first to know about new products, program updates and behind-the-scenes.",
    "follower_count": 4263785,
    "id": "424605139806979476",
    "is_collaborative": false,
    "name": "Official news",
    "owner_name": "Pinterest",
    "owner_username": "pinterest",
    "pin_count": 50,
    "platform": "pinterest",
    "privacy": "public",
    "section_count": 0,
    "url": "https://www.pinterest.com/pinterest/official-news/"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the board. |
| `results.name` | The display name of the board. |
| `results.description` | The descriptive text associated with the board. |
| `results.follower_count` | The number of Pinterest users following the board. |
| `results.pin_count` | The total number of pins saved to the board. |
| `results.owner_username` | The handle of the Pinterest user who owns the board. |
| `results.is_collaborative` | Indicates whether multiple users can contribute pins to the board. |
| `results.privacy` | The visibility level of the board, such as public. |

### Notes

- The url parameter requires a board URL formatted as /username/boardname/ or its full web address.
- Pin URLs cannot be submitted to this endpoint.
- Returns an action value of board_detail alongside the parsed board object.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/board-detail.json`](../../../catalog/models/pinterest/board-detail.json) · Store page: https://www.sandbase.ai/model/pinterest/board-detail
