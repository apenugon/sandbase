# Medium Author Profile API: pricing, parameters and code examples

`medium/profile` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fprofile#inspect)

**Price:** $0.002374 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile details for a Medium user using their username or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002374 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002374)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/profile", "username": "medium"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/profile', {'username': 'medium'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/profile", {
  "username": "medium"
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
	result, err := c.Run(ctx, "medium/profile", sandbase.Params{
		"username": "medium",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A Medium username such as medium, with or without @, or a profile link.  |

## Details

This endpoint returns public account metadata for a specific Medium author. It requires a username or full profile URL to retrieve profile details, including follower counts, bio text, and partner program status.

### Use cases

- Analyze follower counts and following activity for specific authors.
- Verify whether an author participates in the Medium Partner Program.
- Extract author bios and linked Twitter handles for creator databases.
- Display author avatars and profile links within external content aggregators.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "medium"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Medium username such as medium, with or without @, or a profile link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "medium",
  "results": {
    "avatar_url": "https://miro.medium.com/v2/resize:fit:1200/1*8E6Laeaz-zMfU_rkpZUyKw.png",
    "bio": "Everyone’s stories and ideas",
    "display_name": "Medium",
    "follower_count": 1527006,
    "following_count": 3,
    "id": "504c7870fdb6",
    "is_partner": true,
    "platform": "medium",
    "twitter_username": "Medium",
    "url": "https://medium.com/@Medium",
    "username": "Medium"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique alphanumeric identifier for the Medium user account. |
| `results.username` | Account handle on Medium. |
| `results.display_name` | Public name displayed on the author profile. |
| `results.bio` | Profile description or biography. |
| `results.avatar_url` | Direct link to the author profile image. |
| `results.follower_count` | Total number of accounts following this author. |
| `results.following_count` | Total number of accounts this author follows. |
| `results.is_partner` | Boolean indicator showing if the account is in the Medium Partner Program. |
| `results.twitter_username` | Connected Twitter handle associated with the account. |
| `results.url` | Direct web address for the Medium profile. |

### Notes

- Accepts handles with or without the leading '@' symbol, or complete profile links.
- Returns profile data for one author per request with no pagination.
- Twitter username may be absent if the user has not linked an account.

### Pricing

$0.002374 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/profile.json`](../../../catalog/models/medium/profile.json) · Store page: https://www.sandbase.ai/model/medium/profile
