# Xiaohongshu User Follower List API: pricing, parameters and code examples

`xiaohongshu/followers-list` · data API · Xiaohongshu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xiaohongshu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xiaohongshu%2Ffollowers-list#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

List followers of a specified Xiaohongshu account using a user ID or profile URL. Returns follower profile information, note counts, and audience metrics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Ffollowers-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Ffollowers-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaohongshu/followers-list", "user_id": "59dcceac20e88f3035edb060"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xiaohongshu/followers-list', {'user_id': '59dcceac20e88f3035edb060'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xiaohongshu/followers-list", {
  "user_id": "59dcceac20e88f3035edb060"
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
	result, err := c.Run(ctx, "xiaohongshu/followers-list", sandbase.Params{
		"user_id": "59dcceac20e88f3035edb060",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xiaohongshu/followers-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | Whose followers to list: the 24-character user_id that profile or search_users returns, or a profile link https://www.xiaohongshu.com/user/profile/<ID>. Many accounts hide their follower list; the result is then empty…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. A page usually holds 19 to 20 people and is one call; the…  |

## Details

This endpoint retrieves the public followers for a target Xiaohongshu account. It requires a 24-character user ID or a valid profile link, and supports cursor-based pagination. Results contain follower profiles, usernames, note counts, and follower statistics.

### Use cases

- Analyze audience overlap and community composition across competing creator profiles.
- Identify engaged users and potential micro-influencers within a creator's audience.
- Evaluate follower authenticity and quality by inspecting individual note counts and follower metrics.
- Collect follower profiles to study demographic patterns in specific content categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xiaohongshu/followers-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "59dcceac20e88f3035edb060"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Whose followers to list: the 24-character user_id that profile or search_users returns, or a profile link https://www.xiaohongshu.com/user/profile/<ID>. Many accounts hide their follower list; the result is then empty with empty_reason followers_list_hidden. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. A page usually holds 19 to 20 people and is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "followers_list",
  "count": 18,
  "next_page_token": "pt1.aKUpiQKMmjOtHdqCKgebjbhc0Vi1wv5MNltBSMlT36VSq57tiHm3hSYG_Z0VxAsYA3lGGrfXecNZHkdzPlAM4UscodQeLqSDWd6TymZlVLhEXgaYgENYNRwEIwZ2wM1lWq65iN0P2OvsSR1jF6KGTpLNf...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "xiaohongshu",
  "results": [
    {
      "avatar_url": "https://sns-avatar-qc-ae.rednotecdn.com/avatar/1040g2jo31in401dkha005pillpe0u6jgkff37k8?imageView2/2/w/80/format/jpg",
      "follower_count": 42,
      "next_page_token": "pt1.aKUpiQKMmjOtHdqCKgebjbhc0Vi1wv5MNltBSMlT36VSq57tiHm3hSYG_Z0VxAsYA3lGGrfXecNZHkdzPlAM4UscodQeLqSDWd6TymZlVLhEXgaYgENYNRwEIwZ2wM1lWq65iN0P2OvsSR1jF6KGTpLNf...",
      "nickname": "独自.",
      "note_count": 7,
      "of_user": "59dcceac20e88f3035edb060",
      "platform": "xiaohongshu",
      "url": "https://www.xiaohongshu.com/user/profile/6655ae5c0000000003031a70",
      "user_id": "6655ae5c0000000003031a70"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of follower records returned in the current page. |
| `next_page_token` | Cursor token passed into subsequent requests to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of followers are available. |
| `results[].user_id` | Unique 24-character identifier of the follower account. |
| `results[].nickname` | Display name of the follower account. |
| `results[].avatar_url` | Direct URL to the follower's profile picture. |
| `results[].follower_count` | Total count of followers that this user has. |
| `results[].note_count` | Total number of posts or notes shared by this follower. |
| `results[].url` | Full URL to the follower's Xiaohongshu web profile. |
| `results[].of_user` | Target user ID whose follower list is being inspected. |

### Notes

- Accepts either a raw 24-character user ID or a full Xiaohongshu profile link as the user_id parameter.
- To retrieve subsequent pages, provide the next_page_token value into page_token on the next request without altering user_id.
- Accounts with private or hidden follower settings return an empty results array with the stop reason followers_list_hidden.
- Each standard page returns approximately 18 to 20 follower records.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xiaohongshu/followers-list.json`](../../../catalog/models/xiaohongshu/followers-list.json) · Store page: https://www.sandbase.ai/model/xiaohongshu/followers-list
