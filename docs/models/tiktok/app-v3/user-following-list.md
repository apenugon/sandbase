# TikTok User Following List API: pricing, parameters and code examples

`tiktok/app-v3/user-following-list` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fapp-v3%2Fuser-following-list#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Returns a list of accounts followed by a target TikTok user. Query using either a numeric user ID or a sec_user_id with support for token and timestamp pagination.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=tiktok%2Fapp-v3%2Fuser-following-list) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=tiktok%2Fapp-v3%2Fuser-following-list)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fuser-following-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fuser-following-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/app-v3/user-following-list", "user_id": "7486586574684881927", "sec_user_id": "MS4wLjABAAAA0lKrE0cVLLZCnVil-n-YEZlOoik9oeO3zOYQ08dqOEOw2pRSXWJdcSFw7lZeZcSP", "count": 20, "min_time": 0}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/app-v3/user-following-list', {'user_id': '7486586574684881927', 'sec_user_id': 'MS4wLjABAAAA0lKrE0cVLLZCnVil-n-YEZlOoik9oeO3zOYQ08dqOEOw2pRSXWJdcSFw7lZeZcSP', 'count': 20, 'min_time': 0})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/app-v3/user-following-list", {
  "user_id": "7486586574684881927",
  "sec_user_id": "MS4wLjABAAAA0lKrE0cVLLZCnVil-n-YEZlOoik9oeO3zOYQ08dqOEOw2pRSXWJdcSFw7lZeZcSP",
  "count": 20,
  "min_time": 0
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
	result, err := c.Run(ctx, "tiktok/app-v3/user-following-list", sandbase.Params{
		"user_id": "7486586574684881927",
		"sec_user_id": "MS4wLjABAAAA0lKrE0cVLLZCnVil-n-YEZlOoik9oeO3zOYQ08dqOEOw2pRSXWJdcSFw7lZeZcSP",
		"count": 20,
		"min_time": 0,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/app-v3/user-following-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | integer |  | Number, do not exceed 20, keep it fixed.  |
| `user_id` | string |  | User ID, this is a pure numeric version of the user ID (one of user_id and sec_user_id)  |
| `min_time` | integer |  | Minimum time for paging, use default value 0 for the first request, and use the min_time value returned by the last request for subsequent requests.  |
| `page_token` | string |  | Page token, use default value "" for the first request, and use the page_token value returned by the last request for subsequent requests.  |
| `sec_user_id` | string |  | User sec_user_id, this is a mixed letter and number version ID (one of user_id and sec_user_id)  |

## Details

Retrieve the list of accounts followed by a user using either `user_id` or `sec_user_id`. Manage pagination across requests using `page_token` and `min_time`.

### Use cases

- Inspect the accounts followed by a target profile.
- Map out user connections and social network graphs.
- Track an influencer's followed accounts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/app-v3/user-following-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "7486586574684881927", "sec_user_id": "MS4wLjABAAAA0lKrE0cVLLZCnVil-n-YEZlOoik9oeO3zOYQ08dqOEOw2pRSXWJdcSFw7lZeZcSP", "count": 20, "min_time": 0}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | integer | No | Number, do not exceed 20, keep it fixed. |
| `user_id` | string | No | User ID, this is a pure numeric version of the user ID (one of user_id and sec_user_id) |
| `min_time` | integer | No | Minimum time for paging, use default value 0 for the first request, and use the min_time value returned by the last request for subsequent requests. |
| `page_token` | string | No | Page token, use default value "" for the first request, and use the page_token value returned by the last request for subsequent requests. |
| `sec_user_id` | string | No | User sec_user_id, this is a mixed letter and number version ID (one of user_id and sec_user_id) |

### Notes

- Requires either `user_id` or `sec_user_id` to identify the target account.
- Supports pagination using `page_token` and `min_time` returned by the preceding response.
- The `count` parameter must not exceed 20.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [TikTok LIVE Status](/apis/tiktok/app-v3/check-live-room-online): Check whether a TikTok LIVE room is currently live by room ID.
- [TikTok Room Online Status Batch](/apis/tiktok/app-v3/check-live-room-online-batch): Returns the online availability status for multiple TikTok broadcast rooms in a single request.
- [TikTok Content Translation](/apis/tiktok/app-v3/content-translate): Translates provided text content into a designated target language.

---
Machine-readable: [`catalog/models/tiktok/app-v3/user-following-list.json`](../../../../catalog/models/tiktok/app-v3/user-following-list.json) · Store page: https://www.sandbase.ai/model/tiktok/app-v3/user-following-list
