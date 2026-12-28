# Pinterest Account Search API: pricing, parameters and code examples

`pinterest/user-search` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-search#inspect)

**Price:** $0.036 per run in this example (actual price may vary) · **Modes:** sync

Search Pinterest profiles by keyword to retrieve account metrics, verification badges, and profile details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.036 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-search", "keyword": "recipes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-search', {'keyword': 'recipes'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-search", {
  "keyword": "recipes"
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
	result, err := c.Run(ctx, "pinterest/user-search", sandbase.Params{
		"keyword": "recipes",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/user-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to search Pinterest accounts for, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns Pinterest profiles matching a specified query term. Results provide account information such as usernames, follower counts, total pins, board counts, and verification status. You provide a search keyword and an optional token to fetch subsequent pages.

### Use cases

- Discover niche influencers across specific content categories.
- Track follower counts and pin activity across competitor profiles.
- Identify verified merchants and brand profiles in a target industry.
- Compile profile links and user handles for social media research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "recipes"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to search Pinterest accounts for, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_search",
  "count": 49,
  "next_page_token": "pt1.fH4WUAcU80BXSc4tAWB-IxFW-yGQX1LKxRgfoTqj9KBj4C3mR0OqAv0M_2OGRo_aN_bNlJB5fth0u9fv_Yr1rLE-HTiVLTVN96Ede9dw7iQM1Xr5ybwXt8VZ8Nj7hnFXDznGBmT-CttMnkAirkTJmtsF3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "avatar_url": "https://i.pinimg.com/280x280_RS/1c/bc/b9/1cbcb9c227e0d1c4cce616954642b234.jpg",
      "board_count": 182,
      "collected_at": "2026-12-27T18:14:51+00:00",
      "follower_count": 4433262,
      "is_verified": true,
      "is_verified_merchant": false,
      "last_saved_at": "2026-12-27T00:09:13+00:00",
      "name": "Skinnytaste Healthy Recipes",
      "pin_count": 42827,
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/skinnytaste/",
      "user_id": "86413024008601927",
      "username": "skinnytaste"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].user_id` | The unique numerical identifier for the Pinterest user. |
| `results[].username` | The unique handle of the user profile. |
| `results[].name` | The display name shown on the user's profile. |
| `results[].follower_count` | The total number of accounts following this profile. |
| `results[].pin_count` | The total number of pins saved to the account. |
| `results[].board_count` | The total number of public boards belonging to the user. |
| `results[].is_verified` | Whether the profile holds a standard verification badge. |
| `results[].last_saved_at` | The ISO 8601 timestamp of the user's most recent pin save. |
| `next_page_token` | A string token used to fetch the next set of search results. |

### Notes

- The keyword parameter accepts search strings up to 100 characters in length.
- Omit page_token on the initial call, then provide the next_page_token value from the response to fetch subsequent items.
- The pagination.has_more boolean indicates whether additional search results are available.

### Pricing

$0.036 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-search.json`](../../../catalog/models/pinterest/user-search.json) · Store page: https://www.sandbase.ai/model/pinterest/user-search
