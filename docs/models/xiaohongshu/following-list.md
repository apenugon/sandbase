# Xiaohongshu User Following List API: pricing, parameters and code examples

`xiaohongshu/following-list` · data API · Xiaohongshu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xiaohongshu.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xiaohongshu%2Ffollowing-list#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

List the accounts followed by a specific Xiaohongshu user using their profile ID or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Ffollowing-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xiaohongshu%2Ffollowing-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaohongshu/following-list", "user_id": "5bec178863f51f0001859bd9"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xiaohongshu/following-list', {'user_id': '5bec178863f51f0001859bd9'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("xiaohongshu/following-list", {
  "user_id": "5bec178863f51f0001859bd9"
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
	result, err := c.Run(ctx, "xiaohongshu/following-list", sandbase.Params{
		"user_id": "5bec178863f51f0001859bd9",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/xiaohongshu/following-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user_id` | string | yes | Whose following list to read: the 24-character user_id that profile or search_users returns, or a profile link https://www.xiaohongshu.com/user/profile/<ID>. Many accounts hide who they follow; the result is then empty…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. A page holds up to 20 accounts and the number varies; each…  |

## Details

This endpoint returns the accounts that a given Xiaohongshu user follows. It requires a 24-character user ID or profile URL, with an optional page token to browse additional pages. If the target account sets their following list to private, the response returns an empty list along with an explanation code.

### Use cases

- Analyze creator interests and network connections by evaluating who they follow.
- Map out community clusters and key opinion leaders within specific market niches.
- Track competitor accounts to identify creators and brands they actively monitor.
- Detect brand affinities and potential partnerships from an influencer's followed accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xiaohongshu/following-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "5bec178863f51f0001859bd9"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Whose following list to read: the 24-character user_id that profile or search_users returns, or a profile link https://www.xiaohongshu.com/user/profile/<ID>. Many accounts hide who they follow; the result is then empty with empty_reason following_list_hidden. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. A page holds up to 20 accounts and the number varies; each page is one call. The last page has no next_page_token and may hold no one. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "following_list",
  "count": 0,
  "empty_reason": {
    "code": "following_list_hidden",
    "message": "This Xiaohongshu account has hidden its following list, so there is no one to return. Retrying the same account will not change the result."
  },
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "xiaohongshu",
  "refund": {
    "credits": 400,
    "status": "succeeded"
  },
  "results": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The type of query executed by the endpoint. |
| `count` | The number of followed accounts included in the current response. |
| `empty_reason.code` | Machine-readable status code explaining why no accounts were returned. |
| `empty_reason.message` | Descriptive text explaining why the results array is empty. |
| `next_page_token` | Pagination token required to fetch the next page, or null if no further pages exist. |
| `pagination.has_more` | Indicates whether additional pages of followed accounts are available. |
| `pagination.page` | The sequential index of the current results page. |
| `pagination.stop_reason` | The reason pagination terminated, such as reaching the end of the list. |

### Notes

- Accepts either a standard 24-character user ID or a full Xiaohongshu profile URL.
- Each page delivers up to 20 accounts; supply the exact next_page_token to retrieve the next page.
- Accounts that hide their following list return an empty results array with the following_list_hidden code.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xiaohongshu/following-list.json`](../../../catalog/models/xiaohongshu/following-list.json) · Store page: https://www.sandbase.ai/model/xiaohongshu/following-list
