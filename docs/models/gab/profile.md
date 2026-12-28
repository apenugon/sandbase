# Gab User Profile Details API: pricing, parameters and code examples

`gab/profile` · data API · Gab · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/gab.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gab%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Get public profile information and account statistics for a Gab user using their handle or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gab%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gab%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gab/profile", "username": "a"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gab/profile', {'username': 'a'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gab/profile", {
  "username": "a"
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
	result, err := c.Run(ctx, "gab/profile", sandbase.Params{
		"username": "a",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gab/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A Gab account handle without @, or a full gab.com/<username> profile URL.  |

## Details

This endpoint returns public account metadata and engagement metrics for a specified Gab account. It provides profile details such as display name, bio, follower metrics, and verification status. The request requires either a Gab username without the @ symbol or a complete profile URL.

### Use cases

- Retrieve follower and following counts to evaluate account reach.
- Inspect account creation dates and verification status for identity checks.
- Extract avatar and header image URLs to display alongside user records.
- Monitor total post volume for individual accounts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gab/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "a"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Gab account handle without @, or a full gab.com/<username> profile URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "gab",
  "results": {
    "avatar_url": "https://m3.gab.com/accounts/avatars/000/000/031/original/7516abf60849bbd1.jpeg",
    "bio": "Saved servant soldier of Jesus Christ. CEO of @gab.",
    "created_at": "2016-08-10T06:02:25+00:00",
    "display_name": "Andrew Torba ✝️",
    "follower_count": 4014371,
    "following_count": 3110,
    "header_url": "https://m3.gab.com/accounts/headers/000/000/031/original/8ae356922cbeb9a6.jpeg",
    "is_pro": true,
    "is_verified": true,
    "platform": "gab",
    "post_count": 80846,
    "url": "https://gab.com/a",
    "user_id": "31",
    "username": "a"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.username` | The Gab account handle. |
| `results.display_name` | The public display name shown on the profile. |
| `results.bio` | The biography text provided by the account owner. |
| `results.follower_count` | The total number of users following this account. |
| `results.following_count` | The total number of users this account follows. |
| `results.post_count` | The total number of posts authored by this account. |
| `results.is_verified` | Indicates whether the account holds verified status. |
| `results.created_at` | The timestamp indicating when the account was registered. |

### Notes

- Accepts either a plain username handle without an @ prefix or a full gab.com profile URL.
- Returns profile metrics and metadata nested within the results object.
- Includes status flags indicating pro membership and verification.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gab/profile.json`](../../../catalog/models/gab/profile.json) · Store page: https://www.sandbase.ai/model/gab/profile
