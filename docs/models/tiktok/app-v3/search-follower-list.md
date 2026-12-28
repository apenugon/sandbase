# TikTok User Follower Search API: pricing, parameters and code examples

`tiktok/app-v3/search-follower-list` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fapp-v3%2Fsearch-follower-list#inspect)

**Price:** $0.001 per call · **Modes:** sync

Searches a specific TikTok user's follower list for accounts matching a nickname keyword. Returns matching follower results and a count based on the provided user ID.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fsearch-follower-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fsearch-follower-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/app-v3/search-follower-list", "keyword": ".v7.v7.v7", "user_id": "7455877271699113003"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/app-v3/search-follower-list', {'keyword': '.v7.v7.v7', 'user_id': '7455877271699113003'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/app-v3/search-follower-list", {
  "keyword": ".v7.v7.v7",
  "user_id": "7455877271699113003"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "tiktok/app-v3/search-follower-list", sandbase.Params{
		"keyword": ".v7.v7.v7",
		"user_id": "7455877271699113003",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/app-v3/search-follower-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Search keyword, the user's nickname contains the keyword to match.  |
| `user_id` | string | yes | User ID, this is a pure numeric version of the user ID, which can be obtained through the get user info API.  |

## Details

Searches one TikTok account's followers for nicknames that contain a keyword. It needs a numeric `user_id` and a `keyword`, and returns the matching followers with a count.

### Use cases

- Check whether an account with a brand name in its nickname follows a target account.
- Find followers of an influencer whose nicknames contain a given word.
- Spot-check a creator's audience for accounts tied to a partner or competitor.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/app-v3/search-follower-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "openai", "user_id": "107955"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search keyword, the user's nickname contains the keyword to match. |
| `user_id` | string | Yes | User ID, this is a pure numeric version of the user ID, which can be obtained through the get user info API. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "keyword": "openai",
  "result_count": 0,
  "results": [],
  "user_id": "107955"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `keyword` | The search keyword from the request. The API matches it against follower nicknames. |
| `user_id` | The numeric ID of the account whose followers were searched. |
| `result_count` | The number of followers that matched the keyword. It is `0` when nothing matched. |
| `results[]` | The list of matching followers. It is an empty list when `result_count` is `0`, as in this example. |

### Notes

- Pass the pure numeric `user_id`. Get it from [TikTok User Profile Details](/apis/tiktok/app-v3/user-profile) or [TikTok User ID by Username](/apis/tiktok/app-v3/user-id-and-sec-user-id-by-username).
- A search with no matches returns `result_count` of `0` and an empty `results` list, not an error.
- To browse followers without a keyword, use [TikTok User Follower List](/apis/tiktok/app-v3/user-follower-list).

### Pricing

$0.001 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

### Related APIs

- [TikTok LIVE Status](/apis/tiktok/app-v3/check-live-room-online): Check whether a TikTok LIVE room is currently live by room ID.
- [TikTok Room Online Status Batch](/apis/tiktok/app-v3/check-live-room-online-batch): Returns the online availability status for multiple TikTok broadcast rooms in a single request.
- [TikTok Content Translation](/apis/tiktok/app-v3/content-translate): Translates provided text content into a designated target language.

---
Machine-readable: [`catalog/models/tiktok/app-v3/search-follower-list.json`](../../../../catalog/models/tiktok/app-v3/search-follower-list.json) · Store page: https://www.sandbase.ai/model/tiktok/app-v3/search-follower-list
