# Telegram User and Bot Profile API: pricing, parameters and code examples

`telegram/user-profile` · data API · Telegram · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/telegram.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=telegram%2Fuser-profile#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get public profile details for a Telegram personal account or bot using a username or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fuser-profile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=telegram%2Fuser-profile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "telegram/user-profile", "username": "BotFather"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('telegram/user-profile', {'username': 'BotFather'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("telegram/user-profile", {
  "username": "BotFather"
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
	result, err := c.Run(ctx, "telegram/user-profile", sandbase.Params{
		"username": "BotFather",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/telegram/user-profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A personal account or bot username such as BotFather (a leading @ is removed), or a t.me/<username> link. A username that does not exist returns 200 with an empty result and empty_reason set to account_not_found; a…  |

## Details

This endpoint retrieves public profile metadata for Telegram user accounts and bots. It requires a username or a t.me URL as input. Output data includes account type, display name, biography, verification status, and monthly user metrics for bots.

### Use cases

- Verify whether a Telegram handle belongs to a personal user or an automated bot.
- Showcase bot activity metrics such as monthly user counts on an external dashboard.
- Inspect profile biographies and display names for user verification workflows.
- Confirm the official verification badge status of public Telegram entities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/telegram/user-profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "BotFather"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A personal account or bot username such as BotFather (a leading @ is removed), or a t.me/<username> link. A username that does not exist returns 200 with an empty result and empty_reason set to account_not_found; a channel or group username returns empty_reason set to not_a_user (use profile for a channel and group for a group). Neither is charged. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_profile",
  "platform": "telegram",
  "results": {
    "avatar_url": "https://cdn1.telesco.pe/file/TYI_Tdq1OL5mGC_vqm7WmaoX2eqduz56E1N1GNs5w9o7jzMTxle29dJCN2A1GIfUIcBI5wDE1q9Z29wgx6N96BwCch2seZcoR4LOLLsu_tro723sBsub-DfPs5nzqpV2...",
    "bio": "BotFather is the one bot to rule them all. Use it to create new bot accounts and manage your existing bots.",
    "is_verified": true,
    "monthly_user_count": 7826750,
    "name": "BotFather",
    "platform": "telegram",
    "type": "bot",
    "url": "https://t.me/BotFather",
    "username": "BotFather"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.avatar_url` | Direct URL to the user or bot profile picture. |
| `results.bio` | Public biography or description text shown on the profile. |
| `results.is_verified` | Boolean flag indicating whether the account holds an official verification badge. |
| `results.monthly_user_count` | Estimated number of monthly active users for bot accounts. |
| `results.name` | Display name of the user or bot. |
| `results.type` | Profile classification, returning either user or bot. |
| `results.url` | Canonical t.me link to the profile. |
| `results.username` | Public handle of the account without the leading symbol. |

### Notes

- Accepts standard usernames, handles with a leading @ symbol, or full t.me URLs.
- Queries for non-existent usernames return an empty result with empty_reason set to account_not_found.
- Channel or group usernames return an empty result with empty_reason set to not_a_user.
- Telegram does not provide numeric account identifiers or follower totals for user and bot profiles.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/telegram/user-profile.json`](../../../catalog/models/telegram/user-profile.json) · Store page: https://www.sandbase.ai/model/telegram/user-profile
