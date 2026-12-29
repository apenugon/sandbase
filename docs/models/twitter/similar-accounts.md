# Twitter Similar Accounts API: pricing, parameters and code examples

`twitter/similar-accounts` · data API · Twitter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/twitter.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fsimilar-accounts#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

List accounts that X recommends as similar to a specified public profile by username.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fsimilar-accounts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fsimilar-accounts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/similar-accounts", "username": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/similar-accounts', {'username': 'nasa'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/similar-accounts", {
  "username": "nasa"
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
	result, err := c.Run(ctx, "twitter/similar-accounts", sandbase.Params{
		"username": "nasa",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/similar-accounts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The X (Twitter) username, without the @ prefix (e.g. nasa).  |

## Details

This endpoint retrieves accounts recommended as similar to a specified public X user. It requires a single username without the leading symbol. Responses provide profile metadata for each account, including follower metrics, verification status, and bio details.

### Use cases

- Discover competing or related brands within the same niche.
- Identify relevant content creators and influencers in a specific domain.
- Map out account clusters and audience overlaps across topics.
- Suggest related profiles inside social media research tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/similar-accounts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The X (Twitter) username, without the @ prefix (e.g. nasa). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "avatarUrl": "https://pbs.twimg.com/profile_images/1879013694367252480/Gxa-Pspq.jpg",
        "bio": "Sharing things I'm learning through my foundation work and other interests.",
        "createdUtc": 1245869050,
        "followers": 65148894,
        "following": 578,
        "id": "50393960",
        "location": "Seattle, WA",
        "name": "Bill Gates",
        "username": "BillGates",
        "verified": true
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the target user profile was located. |
| `data.items[]` | List of user accounts suggested as similar to the requested profile. |
| `data.items[].id` | The unique numerical identifier of the suggested account. |
| `data.items[].username` | The X handle of the suggested account without the '@' prefix. |
| `data.items[].name` | The display name of the suggested account. |
| `data.items[].bio` | The biography text displayed on the user's profile. |
| `data.items[].followers` | The total number of accounts following this user. |
| `data.items[].following` | The total number of accounts this user follows. |
| `data.items[].verified` | Whether the account has verified status. |
| `data.items[].createdUtc` | The Unix timestamp in seconds representing when the account was registered. |

### Notes

- Provide the username parameter without the leading '@' symbol.
- Returns a single page containing usually 10 to 20 accounts.
- If no similar accounts exist for the profile, the items list returns empty.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0012 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/similar-accounts.json`](../../../catalog/models/twitter/similar-accounts.json) · Store page: https://www.sandbase.ai/model/twitter/similar-accounts
