# Threads Suggested Profiles API: pricing, parameters and code examples

`threads/suggested-profiles` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fsuggested-profiles#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List suggested user profiles on Threads alongside their account metrics. Accepts an optional pagination token to fetch additional recommendations.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fsuggested-profiles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fsuggested-profiles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/suggested-profiles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/suggested-profiles', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/suggested-profiles", {});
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
	result, err := c.Run(ctx, "threads/suggested-profiles", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/suggested-profiles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 rows and is one call. Tokens last…  |

## Details

This endpoint returns a list of suggested user profiles on Threads, including verification status, follower counts, and profile links. An initial call needs no parameters, while subsequent calls accept a page token to access more entries.

### Use cases

- Discover emerging creators and accounts recommended by Threads.
- Feed account recommendation carousels in third-party dashboards.
- Audit verification status and audience size across promoted profiles.
- Track changes in platform-recommended accounts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/suggested-profiles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 rows and is one call. Tokens last 24 hours; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "suggested_profiles",
  "count": 10,
  "next_page_token": "pt1.KDACb_ZJMAyhodTS0WbXhV-yjjAHaiMGQbiT6MBBssTB8-WLcQF9InMpLsnCBnggDNc0FjMBnU05eh5b8-OqKBaKxtFEBYMaHAx2EJ8lhmSG6xqDXrujhTK589OWzFH6pXf0mbkPldFwZ2RSG1xP1wMuK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "avatar_url": "https://scontent-lax3-2.cdninstagram.com/v/t51.75761-19/502952421_18383253328137221_6128475903277853153_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=100&_nc_map=ur...",
      "display_name": "shiva.",
      "follower_count": 10187,
      "is_private": false,
      "is_verified": false,
      "platform": "threads",
      "rank": 1,
      "url": "https://www.threads.com/@shivammmm219",
      "user_id": "74979651494",
      "username": "shivammmm219"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].user_id` | Unique identifier for the suggested Threads user. |
| `results[].username` | Account handle for the profile. |
| `results[].display_name` | Public display name shown on the user's profile. |
| `results[].follower_count` | Total number of accounts following this user. |
| `results[].is_verified` | Indicates whether the account has a verified badge. |
| `results[].rank` | Numerical position of the profile within the suggestions list. |
| `results[].avatar_url` | Direct link to the profile picture. |
| `next_page_token` | Token passed into subsequent requests to retrieve the next page of results. |

### Notes

- Omit page_token on the first request to fetch the initial page.
- Each response page returns up to 10 profile results.
- Page tokens remain valid for 24 hours.
- The next_page_token field is omitted on the final page of results.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/suggested-profiles.json`](../../../catalog/models/threads/suggested-profiles.json) · Store page: https://www.sandbase.ai/model/threads/suggested-profiles
