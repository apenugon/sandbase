# Pinterest Comment Likers API: pricing, parameters and code examples

`pinterest/comment-likers` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fcomment-likers#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

List users who liked a specific Pinterest comment using its comment identifier. Returns profile details such as usernames, follower counts, and board statistics.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fcomment-likers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fcomment-likers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/comment-likers", "comment_id": "5063403518780547656"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/comment-likers', {'comment_id': '5063403518780547656'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/comment-likers", {
  "comment_id": "5063403518780547656"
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
	result, err := c.Run(ctx, "pinterest/comment-likers", sandbase.Params{
		"comment_id": "5063403518780547656",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/comment-likers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `comment_id` | string | yes | The id of a comments row (a numeric string).  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint retrieves the profiles of users who liked a designated Pinterest comment. It requires a numeric comment ID and supports cursor-based pagination. Each result item includes profile metrics, verification states, and profile URLs.

### Use cases

- Identify active audience members reacting to comments on branded pins.
- Analyze the follower and board counts of users engaging with specific discussions.
- Inspect engagement patterns and check for automated or private accounts.
- Collect user profiles for social media audience research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/comment-likers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "5063403518780547656"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | The id of a comments row (a numeric string). |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_likers",
  "count": 24,
  "next_page_token": "pt1.UGVFAOsXW_L0XcAhWBPpL7L342EjFeCgX6tl3FUkPPYmYLIIiC0xltOE83h9LhPbnMxgZFl735erUqqx-B2joLBSNPy08vaCLc35rxjvs6taVqcAeYRm31Iga6BLUZV-4U-cjeJWsWf1m_SkjFBAeJ8X3...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "avatar_url": "https://i.pinimg.com/280x280_RS/8f/31/fb/8f31fb3611beeb52749a06451197836d.jpg",
      "board_count": 11,
      "collected_at": "2026-12-27T18:15:47+00:00",
      "follower_count": 6,
      "is_private": false,
      "is_verified": false,
      "is_verified_merchant": false,
      "name": "gabi04",
      "pin_count": 457,
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/gabrielasofiame/",
      "user_id": "810085189131703928",
      "username": "gabrielasofiame"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of liker profiles returned in the current page. |
| `next_page_token` | The pagination token used to request the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of likers are available. |
| `results[].user_id` | The unique numeric identifier of the Pinterest user. |
| `results[].username` | The handle of the user account. |
| `results[].name` | The display name of the user. |
| `results[].follower_count` | The total number of followers following the user. |
| `results[].board_count` | The total number of boards created by the user. |
| `results[].is_private` | Whether the user's account is set to private. |

### Notes

- The comment_id parameter requires a numeric string representing the comment.
- Leave page_token out on the initial request, then pass next_page_token from the response to fetch subsequent pages.
- Profiles marked as private may not include metrics such as pin_count, board_count, or follower_count.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/comment-likers.json`](../../../catalog/models/pinterest/comment-likers.json) · Store page: https://www.sandbase.ai/model/pinterest/comment-likers
