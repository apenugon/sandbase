# Bilibili Game Reviews API: pricing, parameters and code examples

`bilibili/game-reviews` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fgame-reviews#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Retrieve user reviews, ratings, and author details for specific titles listed in Bilibili Game Center using a game identifier or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fgame-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fgame-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/game-reviews", "game_id": "111392"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/game-reviews', {'game_id': '111392'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/game-reviews", {
  "game_id": "111392"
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
	result, err := c.Run(ctx, "bilibili/game-reviews", sandbase.Params{
		"game_id": "111392",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/game-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Review order: default, helpful or latest; default when left out. Keep it the same on every page.  |
| `game_id` | string | yes | The numeric ID of a game in Bilibili's game center, or the link to its detail page, https://www.biligame.com/detail/?id=<game ID>. A value without a recognizable game ID returns 422.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Usually 10 rows per page, set by the platform; each page is…  |

## Details

Fetch user reviews and overall sentiment data for games hosted on Bilibili Game Center. Requests require a numeric game ID or game detail URL, with optional sorting preferences. Responses include text reviews, numeric ratings, reaction counts, and author profile details.

### Use cases

- Analyze player feedback and sentiment trends over time for specific mobile titles.
- Monitor device performance issues reported by users in review comments.
- Track competitor game ratings and reception across version releases.
- Collect detailed game feedback from verified platform users for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/game-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"game_id": "111392"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `game_id` | string | Yes | The numeric ID of a game in Bilibili's game center, or the link to its detail page, https://www.biligame.com/detail/?id=<game ID>. A value without a recognizable game ID returns 422. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Usually 10 rows per page, set by the platform; each page is one call. Tokens last 24 hours, and the last page has no next_page_token. |
| `sort` | string | No | Review order: default, helpful or latest; default when left out. Keep it the same on every page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "game_reviews",
  "count": 10,
  "next_page_token": "pt1.H5INS-_gULVWchkoXhB_oBfgbVhddhW-XcBuCu8hZFDPUSZJiTWtkTbzZXmqz8P9J6ZS-ffvLR7lypP49gMGiyK55IVCS_yHTalZGZGZ7ohK3WEYFo34Br8OAqXFWG1gzsoek8_JCkUfnlg_qNTav4bPr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "author_avatar_url": "https://i2.hdslb.com/bfs/face/adf8bc36df04a0cf3e000f8c7ec97f8f5509093a.jpg",
      "author_id": "3546882500462774",
      "author_level": 5,
      "author_name": "执政王",
      "author_url": "https://space.bilibili.com/3546882500462774",
      "device_name": "iQOO 8 Pro",
      "dislike_count": 1,
      "game_id": "111392",
      "game_review_count": 38162,
      "id": "CM2137201312662687744",
      "is_rating_only": false,
      "like_count": 1,
      "platform": "bilibili",
      "posted_at": "2026-12-27T14:57:55+00:00",
      "rating": 10,
      "rating_scale": 10,
      "reply_count": 0,
      "text": "从开服玩到现在，这是我目前觉得最好玩的二游，卡池不歪是一件，官方听劝是一件…但是，游戏资源越来越少，养成压力越来越大了，深渊第二层需要两队，而我只有夏璐比队，夏儿和璐璐卡不久前才算完全练好，阿比还在发展中…而超限小玉队还是六十级，深渊我打算源千代+兰香子+米砂，可是米砂60级乱配紫装，兰香子72级无专武混乱金装，...",
      "url": "https://www.biligame.com/detail/?id=111392"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of review entries returned in the current response page. |
| `next_page_token` | A string token passed into subsequent requests to retrieve the next page of reviews. |
| `pagination.has_more` | Indicates whether additional pages of reviews remain to be fetched. |
| `results[].id` | The unique identifier assigned to the user review. |
| `results[].author_name` | The platform display name of the user who posted the review. |
| `results[].device_name` | The mobile device model reported by the user when submitting the review. |
| `results[].rating` | The numeric rating given by the reviewer. |
| `results[].rating_scale` | The maximum possible rating value on the evaluation scale. |
| `results[].text` | The written content of the user review. |
| `results[].like_count` | The total number of upvotes or likes received by the review. |

### Notes

- Requests accept either a numeric game ID or the full Bilibili game detail URL.
- Pagination uses a next_page_token that remains valid for 24 hours.
- Sort order can be set to default, helpful, or latest, and must remain consistent across paginated requests.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/game-reviews.json`](../../../catalog/models/bilibili/game-reviews.json) · Store page: https://www.sandbase.ai/model/bilibili/game-reviews
