# Lobsters User Profile Details API: pricing, parameters and code examples

`lobsters/profile` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Fprofile#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get public profile information for a Lobsters user using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/profile", "username": "jcs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/profile', {'username': 'jcs'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/profile", {
  "username": "jcs"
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
	result, err := c.Run(ctx, "lobsters/profile", sandbase.Params{
		"username": "jcs",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A Lobsters username such as jcs, or a profile link such as https://lobste.rs/u/jcs. Other forms are rejected.  |

## Details

This endpoint returns public account details for an individual Lobsters user, including their display name, avatar, and profile link. Optional fields such as biography, join date, and post count appear when visible on the user's public profile. Requests require a single username or profile URL.

### Use cases

- Verify identity and display public account details for Lobsters community members.
- Enrich user profiles in developer community directories with Lobsters avatars and links.
- Check account registration metadata and community activity levels.
- Standardize Lobsters user handles and profile URLs across internal databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/profile" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "jcs"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Lobsters username such as jcs, or a profile link such as https://lobste.rs/u/jcs. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "lobsters",
  "results": {
    "avatar_url": "https://lobste.rs/avatars/jcs-100.png",
    "collected_at": "2026-12-27T08:40:54+00:00",
    "display_name": "jcs",
    "platform": "lobsters",
    "url": "https://lobste.rs/u/jcs",
    "username": "jcs"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The category of operation performed by the platform. |
| `platform` | The name of the target platform. |
| `results.avatar_url` | The direct URL to the user's public profile avatar image. |
| `results.collected_at` | The ISO 8601 timestamp indicating when the profile data was retrieved. |
| `results.display_name` | The public display name shown on the user's account. |
| `results.platform` | The platform identifier associated with the user record. |
| `results.url` | The canonical URL to the user's public profile page. |
| `results.username` | The unique handle identifying the user on Lobsters. |

### Notes

- Accepts either a standard username (such as jcs) or a full profile link (such as https://lobste.rs/u/jcs).
- Fields such as bio, joined_at, and post_count appear in the results object only when publicly exposed by the user.
- Input formats other than the username string or direct profile URL result in an error.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/profile.json`](../../../catalog/models/lobsters/profile.json) · Store page: https://www.sandbase.ai/model/lobsters/profile
