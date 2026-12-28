# Substack Creator Profile Details API: pricing, parameters and code examples

`substack/profile` · data API · Substack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/substack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=substack%2Fprofile#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Look up account metadata, follower counts, and associated newsletters for any Substack author using their handle or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/profile", "username": "astralcodexten"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('substack/profile', {'username': 'astralcodexten'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("substack/profile", {
  "username": "astralcodexten"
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
	result, err := c.Run(ctx, "substack/profile", sandbase.Params{
		"username": "astralcodexten",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/substack/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the target creator handle for profile or notes, accepted as a plain handle (with optional @ prefix) or a full substack.com/@user link. The notes action fetches short creator changes rather than long-form…  |

## Details

This endpoint returns public metadata for a Substack user profile, including follower metrics, account registration timestamps, and newsletter affiliations. It requires a creator handle or a full profile link. Reader metrics such as subscriber counts appear only when explicitly displayed by the account owner.

### Use cases

- Track creator follower metrics over time to evaluate audience growth.
- Identify all newsletters and blogs administered by a specific author.
- Verify creator identity details and account registration dates for directory listings.
- Enrich talent discovery databases with author display names and avatar links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/substack/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "astralcodexten"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the target creator handle for profile or notes, accepted as a plain handle (with optional @ prefix) or a full substack.com/@user link. The notes action fetches short creator changes rather than long-form publication posts. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "substack",
  "results": {
    "avatar_url": "https://substackcdn.com/image/fetch/f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazonaws.com%2Fp...",
    "created_at": "2021-04-16T05:06:04.745000+00:00",
    "display_name": "Scott Alexander",
    "follower_count": 313050,
    "platform": "substack",
    "profile_url": "https://substack.com/@astralcodexten",
    "publications": [
      {
        "handle": "astralcodexten",
        "name": "Astral Codex Ten",
        "role": "admin",
        "url": "https://www.astralcodexten.com"
      }
    ],
    "user_id": "12009663",
    "username": "astralcodexten"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.username` | The unique handle identifying the user on Substack. |
| `results.display_name` | The public name shown on the creator's profile. |
| `results.follower_count` | The exact number of accounts following this user. |
| `results.created_at` | The timestamp indicating when the account was registered. |
| `results.avatar_url` | The direct image link to the creator's profile avatar. |
| `results.publications[].name` | The title of a newsletter associated with the account. |
| `results.publications[].role` | The administrative standing of the author within the newsletter, such as admin. |
| `results.publications[].url` | The web address for the newsletter homepage. |
| `results.user_id` | The internal numerical identifier assigned to the user. |

### Notes

- The username input accepts a plain handle, an @-prefixed handle, or a full substack.com/@user profile URL.
- The follower_count is exact, whereas subscriber counts are rounded and only returned if the creator chooses to display them publicly.
- Subscriber counts measure audience size across newsletters rather than direct profile followers.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/substack/profile.json`](../../../catalog/models/substack/profile.json) · Store page: https://www.sandbase.ai/model/substack/profile
