# NodeSeek User Profile API: pricing, parameters and code examples

`nodeseek/profile` · data API · NodeSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nodeseek.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=nodeseek%2Fprofile#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile metrics and account attributes for a NodeSeek user using their user identifier or space link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=nodeseek%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nodeseek/profile", "user_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nodeseek/profile', {'user_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("nodeseek/profile", {
  "user_id": "1"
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
	result, err := c.Run(ctx, "nodeseek/profile", sandbase.Params{
		"user_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/nodeseek/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | A NodeSeek user number such as 1, the digits in a space link like https://www.nodeseek.com/space/1, or that link itself. Other forms are rejected.  |

## Details

This endpoint returns public account information for a single NodeSeek user, including their level, roles, coin balances, and engagement counts. It requires a numeric user identifier or a direct profile link to retrieve the record.

### Use cases

- Verify member levels and administrative roles before assigning community permissions.
- Track member activity metrics such as post and comment counts over time.
- Inspect coin and stardust balances to monitor forum participation tiers.
- Display public forum biography and follower statistics inside external dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nodeseek/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | A NodeSeek user number such as 1, the digits in a space link like https://www.nodeseek.com/space/1, or that link itself. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "nodeseek",
  "results": {
    "bio": "本论坛的创建者",
    "coin": 8572,
    "collected_at": "2026-12-27T08:42:03+00:00",
    "comment_count": 90,
    "follower_count": 86,
    "following_count": 0,
    "id": "1",
    "is_admin": true,
    "joined_at": "2022-11-23T17:11:12+00:00",
    "level": 6,
    "platform": "nodeseek",
    "post_count": 26,
    "roles": [
      "服主"
    ],
    "stardust": 21,
    "url": "https://www.nodeseek.com/space/1",
    "username": "Lloyd"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numerical identifier of the forum member. |
| `results.username` | Forum handle chosen by the user. |
| `results.bio` | Public biography text displayed on the user profile. |
| `results.level` | Account progression rank reached by the user. |
| `results.coin` | Total amount of forum coins possessed by the account. |
| `results.stardust` | Total amount of stardust currency held by the user. |
| `results.post_count` | Total count of discussion threads started by the user. |
| `results.comment_count` | Total count of responses submitted by the user across discussions. |
| `results.roles[]` | Designated administrative or staff titles assigned to the user. |
| `results.is_admin` | Indicates whether the user possesses forum administrator privileges. |

### Notes

- The user_id parameter accepts a plain numeric user number or a complete profile space link like https://www.nodeseek.com/space/1.
- Supplying alternative identifier formats or malformed URLs leads to an error.
- Results are delivered as a single user object without pagination.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nodeseek/profile.json`](../../../catalog/models/nodeseek/profile.json) · Store page: https://www.sandbase.ai/model/nodeseek/profile
