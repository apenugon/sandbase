# Threads User Following List API: pricing, parameters and code examples

`threads/following-list` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Ffollowing-list#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List accounts followed by a specific Threads profile using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffollowing-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Ffollowing-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/following-list", "username": "zuck"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/following-list', {'username': 'zuck'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/following-list", {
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
	result, err := c.Run(ctx, "threads/following-list", sandbase.Params{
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

Same call via the path form: `POST /v1/api/threads/following-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 rows and is one call. Tokens last…  |

## Details

This endpoint retrieves the accounts that a target Threads profile follows. It requires a username or full profile link and outputs profile metadata for each followed user. Results paginate up to 10 accounts per call.

### Use cases

- Audit the outbound connections of competitor accounts on Threads.
- Analyze network overlap between industry leaders and creators.
- Monitor newly followed accounts for prominent public figures.
- Map relationship graphs across Threads for social network research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/following-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "zuck"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Threads handle (with or without @) for profile, user_posts, followers, user_replies, user_media, user_reposts, followers_list, following_list and engagement. The profile and user_posts actions do not accept full profile URLs; user_replies, user_media, user_reposts, followers_list, following_list and engagement also accept a profile link such as https://www.threads.com/@mosseri. The followers action returns aggregate follower counts; use followers_list and following_list for the accounts themselves. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 10 rows and is one call. Tokens last 24 hours; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "following_list",
  "count": 10,
  "next_page_token": "pt1.Bcc6d5DExNHnYw1AUNUUQGMVBBWs-ccXSlFGX5ARI_i_V3so0yPlPoSAUyJfiBaOERqRnZZTkWQMSm65j9QT-pA34X4ExCrjpRxdNkRczOTDmZu-AxXhaLnOGSpxYKIoVQjuuYnIUcfM0OaNeowsyTvTh...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "avatar_url": "https://scontent-atl3-1.cdninstagram.com/v/t51.82787-19/749041741_17973567066113355_4270024470578417439_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=101&_nc_map=ur...",
      "display_name": "𝕭𝕴𝕷𝕷𝖄 𝕾𝕺𝕽𝕽𝕰𝕹𝕿𝕴𝕹𝕺",
      "follower_count": 2332,
      "is_private": false,
      "is_verified": true,
      "of_user": "zuck",
      "of_user_follower_count": 6510279,
      "of_user_following_count": 462,
      "platform": "threads",
      "rank": 1,
      "url": "https://www.threads.com/@billysorrentino",
      "user_id": "63450793354",
      "username": "billysorrentino"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].username` | The handle of the followed account. |
| `results[].display_name` | The public display name of the followed user. |
| `results[].user_id` | The unique numerical identifier of the followed account. |
| `results[].follower_count` | Total number of followers the followed account has. |
| `results[].is_verified` | Indicates whether the followed account has verified status. |
| `results[].is_private` | Indicates whether the followed account is private. |
| `results[].rank` | The position index of the user within the following list. |
| `next_page_token` | Token to supply as page_token to retrieve the subsequent batch of accounts. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |

### Notes

- The username parameter accepts a plain handle (with or without @) or a complete Threads profile URL.
- Each page returns up to 10 followed accounts.
- Pass the next_page_token into page_token on subsequent calls to continue through the list.
- Page tokens remain valid for 24 hours.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/following-list.json`](../../../catalog/models/threads/following-list.json) · Store page: https://www.sandbase.ai/model/threads/following-list
