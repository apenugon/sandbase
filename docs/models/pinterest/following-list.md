# Pinterest User Following List API: pricing, parameters and code examples

`pinterest/following-list` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Ffollowing-list#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List the accounts that a target Pinterest user follows using their profile handle.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ffollowing-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Ffollowing-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/following-list", "username": "pinterest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/following-list', {'username': 'pinterest'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/following-list", {
  "username": "pinterest"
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
	result, err := c.Run(ctx, "pinterest/following-list", sandbase.Params{
		"username": "pinterest",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/following-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint returns the profiles followed by a designated Pinterest account. It requires a Pinterest username and provides account details including follower numbers, pin counts, and verification status. It also supports cursor-based pagination to traverse long following lists.

### Use cases

- Audit the network and inspiration sources of specific brand profiles.
- Identify potential influencer partnerships by analyzing accounts followed by industry leaders.
- Track competitor following patterns to discover new trends and collaborators.
- Enrich marketing databases with public Pinterest metrics and profile URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/following-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "pinterest"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Pinterest user handle for the profile, user_posts, and boards actions, with or without a leading @. Full profile web URLs are not accepted. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "following_list",
  "count": 50,
  "next_page_token": "pt1.lh-EmDbI9t4ck_MW9Y2HRgEAwK3wgojs0i86zJvzg703sKnMISKy2Lz5Gq0vmp_Urs3h92UUz1hBIZqDywqJuiCvjsCmADAKyvd7ZtAViWhrg4CtDm9Dpxjw0P3kszvhZq8HS9QwDM9vh5VwixD-PDEOn...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "avatar_url": "https://i.pinimg.com/280x280_RS/6c/30/80/6c3080de5d906235b30fb588722636ea.jpg",
      "board_count": 27,
      "collected_at": "2026-12-27T18:16:01+00:00",
      "follower_count": 29577,
      "is_private": false,
      "is_verified": false,
      "is_verified_merchant": false,
      "last_saved_at": "2026-12-07T01:46:55+00:00",
      "name": "Tuckernuck",
      "pin_count": 1208046,
      "platform": "pinterest",
      "rank": 1,
      "url": "https://www.pinterest.com/shoptuckernuck/",
      "user_id": "179299766323122907",
      "username": "shoptuckernuck"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of followed profiles returned in the current page. |
| `next_page_token` | The token string required to fetch the next page of results. |
| `pagination.has_more` | Whether additional followed accounts exist beyond the current page. |
| `results[].user_id` | The unique numerical identifier for the followed Pinterest user. |
| `results[].username` | The handle of the followed Pinterest account. |
| `results[].name` | The display name of the followed account. |
| `results[].follower_count` | The total follower count of the followed account. |
| `results[].board_count` | The total number of boards managed by the followed account. |
| `results[].pin_count` | The total number of pins saved by the followed account. |
| `results[].is_verified` | Indicates whether the followed user is verified on Pinterest. |

### Notes

- Accepts handles with or without a leading '@', but does not accept full profile URLs.
- Pass next_page_token into page_token on subsequent calls to retrieve further pages.
- Each successful page returns up to 50 profiles.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/following-list.json`](../../../catalog/models/pinterest/following-list.json) · Store page: https://www.sandbase.ai/model/pinterest/following-list
