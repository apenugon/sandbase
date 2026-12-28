# Pinterest Followed Boards by Account API: pricing, parameters and code examples

`pinterest/user-following-boards` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fuser-following-boards#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the Pinterest boards that a specific user follows using their username. Returns board metadata, follower counts, pin totals, and owner details.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-following-boards#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fuser-following-boards#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/user-following-boards", "username": "ohjoy"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/user-following-boards', {'username': 'ohjoy'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/user-following-boards", {
  "username": "ohjoy"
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
	result, err := c.Run(ctx, "pinterest/user-following-boards", sandbase.Params{
		"username": "ohjoy",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/user-following-boards` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The username from the profile link pinterest.com/<username>/, with or without a leading @. An account that does not exist returns an empty result.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same. Each page is one call.  |

## Details

This endpoint returns the collection of Pinterest boards followed by a given user account. It requires a Pinterest username and supports pagination for accounts following multiple boards. Output includes board names, descriptions, owner profiles, pin counts, and follower totals.

### Use cases

- Analyze competitor interests by monitoring the boards industry accounts follow.
- Map content affinity and topic trends across curated boards followed by niche influencers.
- Identify influential board owners within specific subject areas for partnership outreach.
- Track changes in an account's curated topic list over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/user-following-boards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "ohjoy"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The username from the profile link pinterest.com/<username>/, with or without a leading @. An account that does not exist returns an empty result. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same. Each page is one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_following_boards",
  "count": 23,
  "next_page_token": "pt1.Tce8ZiR8K-rmqQxxaPNDPxet9qa5M20bz5lVyOzrqKSfI3-aYy_ZImqQ-iNkVOe6wAH154D4PtVAbW2BoMquZSdw_OgTqdsQXCKnAhwJoVDwxm0POI7PySTwKO0_PL0aseu_hEGB0DmAH-YXT3tSOlbvQ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "collaborator_count": 1,
      "collected_at": "2026-12-27T18:16:18+00:00",
      "cover_image_url": "https://i.pinimg.com/474x/3f/60/df/3f60df942f2758d399a112625c56b79b.jpg",
      "created_at": "2024-06-18T18:17:07+00:00",
      "description": "Introducing the Oh Joy! for At Home collection - bright and lively looks for less from designer and lifestyle expert Joy Cho. Create joyful, modern spaces wi...",
      "follower_count": 101458,
      "id": "382383893301400445",
      "is_collaborative": true,
      "name": "Oh Joy! x At Home",
      "owner_avatar_url": "https://i.pinimg.com/280x280_RS/cd/35/7e/cd357e1a053a9829e4beeed85738e8b7.jpg",
      "owner_id": "382383962019877586",
      "owner_name": "At Home",
      "owner_url": "https://www.pinterest.com/athomestores/",
      "owner_username": "athomestores",
      "pin_count": 63,
      "platform": "pinterest",
      "privacy": "public",
      "rank": 1,
      "section_count": 0,
      "url": "https://www.pinterest.com/athomestores/oh-joy-x-at-home/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of followed boards returned in the current response page. |
| `next_page_token` | The token used to retrieve the subsequent page of followed boards. |
| `results[].id` | The unique numerical identifier for the Pinterest board. |
| `results[].name` | The display name of the followed board. |
| `results[].follower_count` | The total number of users following the board. |
| `results[].pin_count` | The total number of pins saved to the board. |
| `results[].is_collaborative` | Indicates whether the board allows multiple contributors. |
| `results[].owner_username` | The username of the Pinterest account that owns the board. |
| `results[].url` | The full web address of the board on Pinterest. |

### Notes

- The username parameter accepts handles with or without an initial @ symbol.
- Provide next_page_token from a previous response to paginate through additional results.
- An invalid or nonexistent username returns an empty result set.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/user-following-boards.json`](../../../catalog/models/pinterest/user-following-boards.json) · Store page: https://www.sandbase.ai/model/pinterest/user-following-boards
