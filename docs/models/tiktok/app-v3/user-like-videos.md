# TikTok User Liked Videos API: pricing, parameters and code examples

`tiktok/app-v3/user-like-videos` · data API · TikTok · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/tiktok.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tiktok%2Fapp-v3%2Fuser-like-videos#inspect)

**Price:** $0.001 per call · **Modes:** sync

Returns liked videos for a specific user using their secure user ID. Supports cursor-based pagination and page size configuration.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fuser-like-videos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tiktok%2Fapp-v3%2Fuser-like-videos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tiktok/app-v3/user-like-videos", "sec_user_id": "1"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tiktok/app-v3/user-like-videos', {'sec_user_id': '1'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tiktok/app-v3/user-like-videos", {
  "sec_user_id": "1"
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
	result, err := c.Run(ctx, "tiktok/app-v3/user-like-videos", sandbase.Params{
		"sec_user_id": "1",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tiktok/app-v3/user-like-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `counts` | integer |  | Number per page  |
| `max_cursor` | integer |  | Maximum cursor, used for paging, the first page is 0, the second page is the max_cursor value in the first response.  |
| `sec_user_id` | string | yes | User sec_user_id  |

## Details

Retrieve liked video data for a TikTok user identified by `sec_user_id`. Supports pagination via `max_cursor` and page limits using `counts`.

### Use cases

- Inspect videos liked by a specific TikTok account.
- Analyze user content preferences and engagement trends.
- Paginate through an account's public like history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tiktok/app-v3/user-like-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sec_user_id": "MS4wLjABAAAAv7iSuuXDJGDvJkmH_vz1qkDZYo1apxgzaxdBSeIuPiM"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sec_user_id` | string | Yes | User sec_user_id |
| `counts` | integer | No | Number per page |
| `max_cursor` | integer | No | Maximum cursor, used for paging, the first page is 0, the second page is the max_cursor value in the first response. |

### Notes

- Requires `sec_user_id` to identify the target profile.
- Set `max_cursor` to 0 for the first page, then pass the returned cursor value for subsequent pages.
- `counts` controls the number of items returned per page.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [TikTok LIVE Status](/apis/tiktok/app-v3/check-live-room-online): Check whether a TikTok LIVE room is currently live by room ID.
- [TikTok Room Online Status Batch](/apis/tiktok/app-v3/check-live-room-online-batch): Returns the online availability status for multiple TikTok broadcast rooms in a single request.
- [TikTok Content Translation](/apis/tiktok/app-v3/content-translate): Translates provided text content into a designated target language.

---
Machine-readable: [`catalog/models/tiktok/app-v3/user-like-videos.json`](../../../../catalog/models/tiktok/app-v3/user-like-videos.json) · Store page: https://www.sandbase.ai/model/tiktok/app-v3/user-like-videos
