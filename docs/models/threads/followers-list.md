# Threads Account Followers API: pricing, parameters and code examples

`threads/followers-list` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ffollowers-list#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List recent followers for a specified Threads profile using a username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffollowers-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffollowers-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/followers-list", "username": "zuck"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/followers-list', {'username': 'zuck'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/followers-list", {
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
	result, err := c.Run(ctx, "threads/followers-list", sandbase.Params{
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

Same call via the path form: `POST /v1/api/threads/followers-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | The Threads account whose followers you want: a username (a leading @ is fine) or a profile link such as https://www.threads.com/@mosseri. Threads shows only about the latest 50 followers of another account.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 rows and is one call. Tokens last…  |

## Details

This endpoint returns the latest followers of a target Threads account, including account identifiers, follower counts, and verification status. It requires a Threads username or profile link, with optional page tokens to retrieve additional results.

### Use cases

- Inspect recent audience additions to track account growth.
- Analyze follower account details, such as verification and privacy settings.
- Identify overlapping followers between competing creators.
- Gather follower profile URLs and display names for creator research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/followers-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "zuck"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The Threads account whose followers you want: a username (a leading @ is fine) or a profile link such as https://www.threads.com/@mosseri. Threads shows only about the latest 50 followers of another account. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 rows and is one call. Tokens last 24 hours; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers_list",
  "count": 10,
  "next_page_token": "pt1.5Q1wobD-DZf7Kkv_pY9UaWU-ELZqk4amMZ7L5Ujcyn8YZAnthOkrwXEp1fqOY3nGFQQD3gzykAm49teLOzLHtC7MKjOAIcv-sSCNjeYnZhX_7Ym_1FGNQUwFskQjO3M1ZPes_c4m2h4jC-MUZIyFYOE38...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "avatar_url": "https://scontent-lax3-2.cdninstagram.com/v/t51.82787-19/557676683_17847422763572359_5774352147411796568_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=111&_nc_map=ur...",
      "display_name": "Annand",
      "follower_count": 4,
      "is_private": false,
      "is_verified": false,
      "of_user": "zuck",
      "of_user_follower_count": 6510279,
      "of_user_following_count": 462,
      "platform": "threads",
      "rank": 1,
      "url": "https://www.threads.com/@annand6885",
      "user_id": "77233548358",
      "username": "annand6885"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of follower records returned in the current page. |
| `next_page_token` | Cursor token used to fetch the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional follower pages exist. |
| `results[].username` | Handle of the follower account. |
| `results[].display_name` | Public name displayed on the follower profile. |
| `results[].user_id` | Unique numeric identifier of the follower account. |
| `results[].follower_count` | Total follower count of the follower profile. |
| `results[].is_verified` | Indicates whether the follower account has a verified badge. |
| `results[].is_private` | Indicates whether the follower account is set to private. |
| `results[].of_user_follower_count` | Total follower count of the queried account at the time of the request. |

### Notes

- Accepts a plain handle, a handle prefixed with '@', or a full Threads profile link.
- Threads only exposes approximately the 50 most recent followers for any given profile.
- Results return up to 10 entries per page; supply the received next_page_token value into page_token to fetch following pages.
- Page tokens expire after 24 hours, and the final page omits next_page_token.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/followers-list.json`](../../../catalog/models/threads/followers-list.json) · Store page: https://www.sandbase.ai/model/threads/followers-list
