# Pinterest Profile Details API: pricing, parameters and code examples

`pinterest/profile` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get public profile metrics, account metadata, and content totals for a Pinterest user by their handle.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/profile", "username": "pinterest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/profile', {'username': 'pinterest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/profile", {
  "username": "pinterest"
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
	result, err := c.Run(ctx, "pinterest/profile", sandbase.Params{
		"username": "pinterest",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted.  |

## Details

This endpoint returns comprehensive public profile information for a specified Pinterest account. It accepts a user handle and provides engagement statistics, board counts, verification flags, and profile media links.

### Use cases

- Monitor follower growth and monthly viewer metrics for brand accounts over time.
- Verify account authenticity and partnership status prior to influencer collaborations.
- Extract profile links, avatars, and website URLs to enrich social CRM profiles.
- Audit public content volume including total pins, boards, and story pins.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pinterest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "pinterest",
  "results": {
    "avatar_url": "https://i.pinimg.com/280x280_RS/1c/b5/61/1cb561c8e7b9c709f78d110a4b5f0863.jpg",
    "banner_url": "https://i.pinimg.com/originals/68/e2/7f/68e27f34a51fda06520a4eca1c31a982.jpg",
    "bio": "Find your reason to go offline. 📌",
    "board_count": 178,
    "collected_at": "2026-12-27T18:14:47+00:00",
    "created_at": "2012-08-16T06:25:03+00:00",
    "follower_count": 6278067,
    "following_count": 395,
    "following_user_count": 316,
    "group_board_count": 110,
    "has_shop": false,
    "is_domain_verified": true,
    "is_partner": true,
    "is_private": false,
    "is_verified": true,
    "is_verified_merchant": false,
    "last_saved_at": "2026-12-17T21:35:53+00:00",
    "monthly_view_count": 10000001,
    "name": "Pinterest",
    "pin_count": 99357,
    "platform": "pinterest",
    "story_pin_count": 497,
    "url": "https://www.pinterest.com/pinterest/",
    "user_id": "424605208526455283",
    "username": "pinterest",
    "video_count": 0,
    "website": "http://www.pinterest.com",
    "website_domain": "www.pinterest.com"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.user_id` | The unique numerical identifier for the Pinterest user account. |
| `results.username` | The account handle on Pinterest. |
| `results.name` | The public display name of the user. |
| `results.bio` | The biography or description text displayed on the profile. |
| `results.follower_count` | The total number of accounts following this profile. |
| `results.monthly_view_count` | The estimated number of views the profile receives in a month. |
| `results.pin_count` | The total number of pins associated with the account. |
| `results.board_count` | The total number of boards organized by the user. |
| `results.is_verified` | Indicates whether the account holds an official verification badge. |

### Notes

- Accepts the username handle with or without a leading @ symbol.
- Full web profile URLs are not accepted in the username parameter.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/profile.json`](../../../catalog/models/pinterest/profile.json) · Store page: https://www.sandbase.ai/model/pinterest/profile
