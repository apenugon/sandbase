# Douyin User Series List API: pricing, parameters and code examples

`douyin/app-v3/user-series-list` · data API · Douyin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/douyin.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douyin%2Fapp-v3%2Fuser-series-list#inspect)

**Price:** $0.001 per call (free daily quota) · **Modes:** sync

Returns a list of video series or playlet collections for a specific Douyin user. Query by user ID or encrypted user ID, with pagination supported via a cursor.

## Pricing

- **$0.001 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=douyin%2Fapp-v3%2Fuser-series-list) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=douyin%2Fapp-v3%2Fuser-series-list)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fapp-v3%2Fuser-series-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douyin%2Fapp-v3%2Fuser-series-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyin/app-v3/user-series-list"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douyin/app-v3/user-series-list', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douyin/app-v3/user-series-list", {});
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
	result, err := c.Run(ctx, "douyin/app-v3/user-series-list", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douyin/app-v3/user-series-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | integer |  | Cursor, used for paging, the first page is 0, the second page is the cursor value in the first response.  |
| `user_id` | string |  | User id  |
| `sec_user_id` | string |  | User encrypted id  |

## Details

Retrieve playlet and series collections associated with an account by providing `user_id` or `sec_user_id`. Pagination is handled through the `cursor` parameter.

### Use cases

- Browse playlet collections hosted by a specific Douyin creator.
- Track episodic video series released across user profiles.
- Paginate through cataloged video compilations for content discovery.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douyin/app-v3/user-series-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | integer | No | Cursor, used for paging, the first page is 0, the second page is the cursor value in the first response. |
| `user_id` | string | No | User id |
| `sec_user_id` | string | No | User encrypted id |

### Notes

- Set `cursor` to 0 for the first page, then pass the cursor value from the previous response for subsequent pages.
- Identify target accounts using either `user_id` or `sec_user_id`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Douyin Brand Hot Search List](/apis/douyin/app-v3/brand-hot-search-list): Returns the current Douyin brand hot search list and category data.
- [Douyin Brand Hot Search List Detail](/apis/douyin/app-v3/brand-hot-search-list-detail): Returns detailed brand hot search list data from Douyin for a specific category.
- [Douyin Short Link Generator](/apis/douyin/app-v3/generate-short-url): Converts a standard Douyin web link into a shortened Douyin URL.

---
Machine-readable: [`catalog/models/douyin/app-v3/user-series-list.json`](../../../../catalog/models/douyin/app-v3/user-series-list.json) · Store page: https://www.sandbase.ai/model/douyin/app-v3/user-series-list
