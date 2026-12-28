# Bilibili Account Search API: pricing, parameters and code examples

`bilibili/user-search` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fuser-search#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Search Bilibili accounts by nickname or keyword to retrieve profile identifiers, follower counts, verification statuses, and recent uploads.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fuser-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fuser-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/user-search", "keyword": "编程"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/user-search', {'keyword': '编程'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/user-search", {
  "keyword": "编程"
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
	result, err := c.Run(ctx, "bilibili/user-search", sandbase.Params{
		"keyword": "编程",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/user-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Nickname or keyword to find Bilibili accounts. The returned user_id works in profile, user_posts and followers.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 20 accounts per page; each page is one call. Tokens…  |

## Details

This endpoint returns matching Bilibili user accounts based on a provided keyword. Results include channel details such as user IDs, follower metrics, account levels, and recent video IDs. It accepts an optional pagination token to navigate across pages.

### Use cases

- Locate content creator user IDs for further data extraction.
- Monitor competitor account metrics and recent video activity.
- Identify prominent influencers within specific topic niches.
- Verify official organization channels on the platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/user-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "编程"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Nickname or keyword to find Bilibili accounts. The returned user_id works in profile, user_posts and followers. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 20 accounts per page; each page is one call. Tokens last 24 hours, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_search",
  "count": 20,
  "next_page_token": "pt1.9WM-JAFQpmZG_aeKpU-tFgVm8IhHAKsHcHc1uDIutqv3-eImSvpNItOAwcPp4R7kJlvy7YNT3XFSD8_XGSPjFuiQrnTeS-Jdg44DkVTf-MlbwrRzAN3evbuLha9R3DCuH9wS1eshJaaABRg-6f_XKnW5g...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "avatar_url": "https://i1.hdslb.com/bfs/face/1accf9285f0763e70a92ec292e58edb8c4d69044.jpg",
      "follower_count": 251,
      "is_verified": false,
      "level": 5,
      "live_room_id": "26882677",
      "name": "编程",
      "platform": "bilibili",
      "recent_video_ids": [
        "BV1QhdHY4EEc"
      ],
      "url": "https://space.bilibili.com/11068470",
      "user_id": "11068470",
      "video_count": 28
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].user_id` | Unique numeric identifier for the Bilibili account. |
| `results[].name` | Display nickname of the Bilibili account. |
| `results[].follower_count` | Total number of users following the account. |
| `results[].video_count` | Total number of videos uploaded by the account. |
| `results[].is_verified` | Boolean status indicating whether the account has official verification. |
| `results[].verified_title` | Official verification label or organization description, if applicable. |
| `results[].recent_video_ids[]` | List of identifiers for recently uploaded videos. |
| `next_page_token` | Token used to retrieve the subsequent page of search results. |

### Notes

- Each page yields up to 20 account records.
- To access subsequent records, pass next_page_token into page_token while keeping keyword unchanged.
- Pagination tokens expire after 24 hours and next_page_token is omitted on the final page.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/user-search.json`](../../../catalog/models/bilibili/user-search.json) · Store page: https://www.sandbase.ai/model/bilibili/user-search
