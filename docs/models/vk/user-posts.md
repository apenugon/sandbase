# VK User and Community Posts API: pricing, parameters and code examples

`vk/user-posts` · data API · VK · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/vk.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=vk%2Fuser-posts#inspect)

**Price:** $0.007645–$0.038225 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve wall posts from a specific VK profile or community by handle, numeric ID, or page URL. Returns post content, attached media URLs, and engagement metrics including likes, reposts, and views.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.007645 |
| limit=20 | 0.007645 |
| limit=100 | 0.038225 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.007645 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=vk%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vk/user-posts", "username": "durov"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('vk/user-posts', {'username': 'durov'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("vk/user-posts", {
  "username": "durov"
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
	result, err := c.Run(ctx, "vk/user-posts", sandbase.Params{
		"username": "durov",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/vk/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `username` | string | yes | Identifies the target public profile or community for the user_posts action. Accepts a short name, a numeric club ID, a numeric owner ID, or a full profile/wall URL (e.g., vk.com links), rather than just personal user…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves wall posts from public VK personal accounts and community pages. It accepts an identifier such as a short username, numeric ID, or full profile URL, along with optional pagination controls. Output data includes post text, author details, view counts, and engagement totals.

### Use cases

- Track engagement metrics such as views, likes, and reposts across public community announcements.
- Archive historical wall posts and attached media URLs from target user profiles.
- Extract text from public posts for brand sentiment and keyword monitoring on VK.
- Monitor feed updates from public figures and organizations over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/vk/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "durov"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Identifies the target public profile or community for the user_posts action. Accepts a short name, a numeric club ID, a numeric owner ID, or a full profile/wall URL (e.g., vk.com links), rather than just personal user handles. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 20,
  "next_page_token": "pt1.8NkellSkoF8Fqgby2Fht3csyUcr7fRY6dA7_q_ZmMwI0Lyq2JxxHTVgyWSTBk-NG6YN-Zu0_f_I5YjQOM474KD96ORdysy4a8jNBUVU6m1mv1G4LdxfVBLHskycdiHjwL2hi8MDq3tripVpUaKwnd4lok...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "vk",
  "results": [
    {
      "author_avatar": "https://sun9-81.userapi.com/s/v1/ig1/2GR_vzJCKZs-MYxN22VujC9ldMWNzEFV85GLUiCqtyQJB7cmrDxAofgPD5-fsrtjzhDOpkjSu4hhTw.jpg?quality=96&crop=514,119,337,337&blur=...",
      "author_id": 1,
      "author_name": "Павел Дуров",
      "author_type": "profile",
      "author_url": "https://vk.com/durov",
      "comment_count": 0,
      "id": "1_2442097",
      "like_count": 244148,
      "platform": "vk",
      "posted_at": "2018-05-08T18:59:24+00:00",
      "repost_count": 14947,
      "text": "Иногда говорят, что Telegram был заблокирован в России, так как “закон есть закон”. Однако Telegram заблокирован в России как раз вопреки главному закону стр...",
      "url": "https://vk.com/wall1_2442097",
      "view_count": 16074103
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token to pass in the subsequent request to fetch the next page of results. |
| `pagination.has_more` | Boolean indicator showing if additional pages of posts are available. |
| `results[].id` | Unique identifier of the post. |
| `results[].author_name` | Display name of the user or community that owns the wall post. |
| `results[].posted_at` | Timestamp indicating when the post appeared, in ISO 8601 format. |
| `results[].text` | Full text body of the post. |
| `results[].media_urls[]` | List of URLs for media attachments linked to the post. |
| `results[].like_count` | Total count of likes on the post. |
| `results[].repost_count` | Total count of reposts and shares for the post. |
| `results[].view_count` | Total number of views recorded on the post. |

### Notes

- The username field accepts a short name, a numeric owner or club ID, or a full VK URL.
- The limit parameter controls the number of items returned per request and accepts values from 1 to 100, defaulting to 20.
- Pagination tokens remain valid for 24 hours, and the final page omits the next_page_token field.

### Pricing

$0.007645 per block of 20 rows: the default 20 rows cost $0.007645, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/vk/user-posts.json`](../../../catalog/models/vk/user-posts.json) · Store page: https://www.sandbase.ai/model/vk/user-posts
