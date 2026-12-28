# Dribbble Designer Profiles API: pricing, parameters and code examples

`dribbble/profile` · data API · Dribbble · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dribbble.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dribbble%2Fprofile#inspect)

**Price:** $0.005396 per run in this example (actual price may vary) · **Modes:** sync

Fetch public account details, professional status, and listed skills for a specific Dribbble user handle.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.005396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.005396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dribbble%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dribbble/profile", "username": "dribbble"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dribbble/profile', {'username': 'dribbble'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dribbble/profile", {
  "username": "dribbble"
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
	result, err := c.Run(ctx, "dribbble/profile", sandbase.Params{
		"username": "dribbble",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dribbble/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Dribbble designer profile handle extracted from the profile URL path, passed without an @ prefix or full URL structure. Used by profile queries to fetch user account details, not individual shot IDs.  |

## Details

This endpoint returns public profile data for a Dribbble account, including follower statistics, bio, listed skills, and hiring availability. Requests require a single Dribbble username handle without URL structures or prefixes.

### Use cases

- Screen prospective freelance designers by checking their availability for hire and listed skills.
- Verify follower counts and Pro subscription status for design talent assessment.
- Enrich internal recruitment databases with designer bios, headlines, and portfolio links.
- Track growth metrics such as follower and following totals for specific creator accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dribbble/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "dribbble"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Dribbble designer profile handle extracted from the profile URL path, passed without an @ prefix or full URL structure. Used by profile queries to fetch user account details, not individual shot IDs. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "dribbble",
  "results": {
    "available_for_hire": false,
    "bio": "The world’s leading platform for designers and creative professionals, where tens of millions discover top talent, their work, and the services they offer.",
    "follower_count": 148876,
    "following_count": 153,
    "headline": "Stuff we’re working on at Dribbble HQ.",
    "is_pro": true,
    "location": "",
    "name": "Dribbble",
    "platform": "dribbble",
    "skills": [
      "3 pointers"
    ],
    "url": "https://dribbble.com/dribbble",
    "user_id": "39",
    "username": "dribbble"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.available_for_hire` | Indicates whether the designer is currently open to freelance or full-time opportunities. |
| `results.bio` | The biography text displayed on the user's profile page. |
| `results.follower_count` | The total number of accounts following this profile. |
| `results.following_count` | The total number of accounts this user follows. |
| `results.headline` | The short promotional tagline or status displayed beneath the designer's name. |
| `results.is_pro` | Indicates whether the account maintains an active Dribbble Pro membership. |
| `results.skills[]` | A specific design discipline or specialty tagged on the user profile. |
| `results.user_id` | The unique numeric identifier assigned to the Dribbble user account. |
| `results.username` | The unique handle identifying the designer profile on Dribbble. |

### Notes

- Provide the username parameter as a plain handle without leading '@' characters or full URL strings.
- Input values must target designer profile handles rather than individual shot or project identifiers.
- Fields such as location return an empty string when unpopulated by the user.

### Pricing

$0.005396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dribbble/profile.json`](../../../catalog/models/dribbble/profile.json) · Store page: https://www.sandbase.ai/model/dribbble/profile
