# Bilibili Follower and Following Counts API: pricing, parameters and code examples

`bilibili/followers` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Ffollowers#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get follower and following totals for any Bilibili account using its numeric member ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/followers", "user_id": "946974"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/followers', {'user_id': '946974'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/followers", {
  "user_id": "946974"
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
	result, err := c.Run(ctx, "bilibili/followers", sandbase.Params{
		"user_id": "946974",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | The account's numeric mid, the number in https://space.bilibili.com/<mid>. Nicknames are not accepted; find the account with user_search first and pass its user_id. Returns only the follower and following counts; use…  |

## Details

This endpoint returns the follower and following counts for a designated Bilibili user. It requires the account's numeric member ID (mid), which is found in the user's space URL. Profile metadata like names, bios, and account levels are excluded from the output.

### Use cases

- Track audience growth metrics over time for specific content creators.
- Evaluate creator reach and audience size before initiating sponsorship agreements.
- Monitor competitor following-to-follower ratios across target categories.
- Build internal dashboards displaying social audience volume for Bilibili channels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "946974"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | The account's numeric mid, the number in https://space.bilibili.com/<mid>. Nicknames are not accepted; find the account with user_search first and pass its user_id. Returns only the follower and following counts; use profile for name, bio, level and the rest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers",
  "platform": "bilibili",
  "results": {
    "follower_count": 19390409,
    "following_count": 688,
    "platform": "bilibili",
    "url": "https://space.bilibili.com/946974",
    "user_id": "946974"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Identifier indicating the type of query performed. |
| `platform` | Platform identifier for the overall response object. |
| `results.follower_count` | Total count of users currently following this account. |
| `results.following_count` | Total count of accounts this user currently follows. |
| `results.platform` | Platform identifier associated with the user record. |
| `results.url` | Direct link to the user's public space page. |
| `results.user_id` | Numeric member ID (mid) of the requested account. |

### Notes

- The user_id input requires a numeric member ID (mid) rather than a display name or nickname.
- Use a search endpoint first if you need to resolve an account nickname to its numeric user_id.
- This endpoint outputs follower and following numbers only; other profile details must be queried separately.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/followers.json`](../../../catalog/models/bilibili/followers.json) · Store page: https://www.sandbase.ai/model/bilibili/followers
