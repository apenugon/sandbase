# Threads Follower Counts API: pricing, parameters and code examples

`threads/followers` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ffollowers#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve aggregate follower counts, following numbers, and profile status metrics for a specified Threads handle.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/followers", "username": "zuck"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/followers', {'username': 'zuck'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/followers", {
  "username": "zuck"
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
	result, err := c.Run(ctx, "threads/followers", sandbase.Params{
		"username": "zuck",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `channel` | string |  | Provides a compatibility fallback for specifying an account handle in the followers action. It takes lower precedence than username and returns follower counts rather than channel or group member lists.  |
| `username` | string | yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not…  |

## Details

This endpoint returns aggregate follower metrics and public account status details for a Threads profile. It requires a Threads handle passed into the username parameter, with an optional channel parameter as a fallback. Results include follower and view counts rather than individual user lists.

### Use cases

- Track creator audience size and growth trends over time.
- Verify profile authenticity and badge status prior to influencer partnerships.
- Benchmark follower and view numbers against competing industry profiles.
- Display public follower counts on external analytics dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "zuck"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not accept full profile URLs; user_replies, user_media, user_reposts, followers_list, following_list and engagement also accept a profile link such as https://www.threads.com/@mosseri. The followers action returns aggregate follower counts; use followers_list and following_list for the accounts themselves. |
| `channel` | string | No | Provides a compatibility fallback for specifying an account handle in the followers action. It takes lower precedence than username and returns follower counts rather than channel or group member lists. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers",
  "platform": "threads",
  "results": {
    "avatar_url": "https://scontent-lax7-1.cdninstagram.com/v/t51.82787-19/825322135_17989325280103224_1252773933700107438_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=107&_nc_map=ur...",
    "display_name": "Mark Zuckerberg",
    "follower_count": 6510279,
    "following_count": 462,
    "id": "zuck",
    "is_private": false,
    "is_verified": true,
    "platform": "threads",
    "precision": "exact",
    "public_view_count": 17792266,
    "public_view_count_end": "2026-12-26",
    "public_view_count_start": "2026-11-27",
    "url": "https://www.threads.com/@zuck",
    "username": "zuck"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The action executed for this request. |
| `platform` | The platform associated with the data. |
| `results.username` | The Threads account handle. |
| `results.display_name` | The public profile name. |
| `results.follower_count` | The total number of users following the account. |
| `results.following_count` | The total number of accounts the user follows. |
| `results.is_verified` | Indicates whether the profile has a verified badge. |
| `results.precision` | Indicates whether the returned metric is exact or rounded. |
| `results.public_view_count` | The total recorded view count across public content for the indicated period. |

### Notes

- The username field accepts handles with or without the leading @ symbol.
- The channel parameter acts as a secondary fallback handle and has lower precedence than username.
- This endpoint returns aggregate counts rather than individual user profiles or follower lists.
- Depending on the query, some responses return only the follower_count field or a reduced set of metrics.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/followers.json`](../../../catalog/models/threads/followers.json) · Store page: https://www.sandbase.ai/model/threads/followers
