# Pinterest Featured Boards API: pricing, parameters and code examples

`pinterest/featured-boards` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ffeatured-boards#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List currently featured boards on Pinterest along with engagement counts, descriptions, and owner details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ffeatured-boards#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ffeatured-boards#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/featured-boards"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/featured-boards', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/featured-boards", {});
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
	result, err := c.Run(ctx, "pinterest/featured-boards", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/featured-boards` with the body above minus `model`.

## Details

Returns a ranked collection of featured Pinterest boards. Each result provides board metadata, including pin counts, follower totals, cover images, and creator profile information. The endpoint requires an empty request body without parameters.

### Use cases

- Track trending themes and seasonal topics highlighted on Pinterest.
- Monitor engagement metrics such as follower counts across curated boards.
- Identify prominent Pinterest accounts running highlighted collections.
- Collect direct links and cover image assets for design inspiration feeds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/featured-boards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "featured_boards",
  "count": 10,
  "platform": "pinterest",
  "results": [
    {
      "collaborator_count": 0,
      "collected_at": "2026-12-27T18:16:15+00:00",
      "cover_image_url": "https://i.pinimg.com/474x/fd/2b/cd/fd2bcdc99c0843641c57095b91a15b57.jpg",
      "created_at": "2025-09-03T18:09:11+00:00",
      "description": "From classic ‘90s throwbacks to clever pop culture nods, these trending ideas are perfect for your next party.",
      "follower_count": 8945,
      "id": "893683188496908716",
      "is_collaborative": false,
      "name": "Trending halloween costumes",
      "owner_avatar_url": "https://i.pinimg.com/280x280_RS/1c/b5/61/1cb561c8e7b9c709f78d110a4b5f0863.jpg",
      "owner_id": "893683257214978375",
      "owner_name": "Fashion",
      "owner_url": "https://www.pinterest.com/fashion/",
      "owner_username": "fashion",
      "pin_count": 63,
      "platform": "pinterest",
      "privacy": "public",
      "rank": 1,
      "section_count": 0,
      "url": "https://www.pinterest.com/fashion/trending-halloween-costumes/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique numeric identifier for the featured board. |
| `results[].name` | Title of the board. |
| `results[].description` | Text description explaining the board theme. |
| `results[].follower_count` | Total number of users following the board. |
| `results[].pin_count` | Total number of pins saved to the board. |
| `results[].rank` | Position of the board within the featured list. |
| `results[].owner_username` | Pinterest username of the account that owns the board. |
| `results[].owner_name` | Display name of the account that owns the board. |
| `results[].url` | Direct URL to access the board on Pinterest. |

### Notes

- This endpoint accepts an empty JSON object with no required parameters.
- The rank field indicates the relative order of each board in the featured list.
- Timestamps are provided in ISO 8601 format with UTC offsets.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/featured-boards.json`](../../../catalog/models/pinterest/featured-boards.json) · Store page: https://www.sandbase.ai/model/pinterest/featured-boards
