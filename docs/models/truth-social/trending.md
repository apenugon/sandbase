# Truth Social Trending Posts API: pricing, parameters and code examples

`truth-social/trending` · data API · Truth Social · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/truth-social.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=truth-social%2Ftrending#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List currently trending posts on Truth Social along with author profiles, engagement metrics, and attached media using optional pagination controls.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=truth-social%2Ftrending#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=truth-social%2Ftrending#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "truth-social/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('truth-social/trending', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("truth-social/trending", {});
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
	result, err := c.Run(ctx, "truth-social/trending", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/truth-social/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns current trending posts on Truth Social with author details, interaction numbers, text, and media attachments. It accepts an optional result limit and a pagination token to browse through multiple pages of trending content.

### Use cases

- Monitor high-engagement political conversations and trending narratives on Truth Social.
- Track viral media attachments and top posts from prominent platform figures.
- Analyze current engagement benchmarks including likes, replies, and reposts.
- Feed trending public posts into external sentiment analysis and content dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/truth-social/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 20,
  "next_page_token": "pt1.FK9e72Mfl_F9UPPj4Rr-lEufJCBMe7w2Wfpx5br13PFpfSFPMuERPCuQKhtXQdMh_1bwqhJR5mTYQNfOV6YCBXJM6y579hT4GKDmpKACSaJ2DmjwIXJK6rcgeIeGUb95nEjjAmcFvFr9uUP5Ve2mkNfvf...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "truth_social",
  "results": [
    {
      "author_follower_count": 13245139,
      "author_id": "107780257626128497",
      "author_name": "Donald J. Trump",
      "author_username": "realDonaldTrump",
      "author_verified": true,
      "id": "117855848548247821",
      "is_reply": false,
      "is_repost": false,
      "like_count": 15941,
      "media": [
        {
          "preview_url": "https://static-assets-1.truthsocial.com/tmtg:prime-ts-assets/media_attachments/thumbnails/117/855/847/960/875/026/original/764c15c2e7f7460c.jpg",
          "type": "video",
          "url": "https://static-assets-1.truthsocial.com/tmtg:prime-ts-assets/media_attachments/files/117/855/847/960/875/026/original/49fea2aa8f3f9ad5.mp4"
        }
      ],
      "platform": "truth_social",
      "posted_at": "2026-12-27T02:12:12.778000+00:00",
      "reply_count": 2360,
      "repost_count": 3574,
      "text": "",
      "url": "https://truthsocial.com/@realDonaldTrump/117855848548247821"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of trending post records returned in the current response. |
| `next_page_token` | A token to pass into subsequent calls to retrieve the next set of results. |
| `pagination.has_more` | Indicates whether additional pages of trending posts are available. |
| `results[].id` | The unique identifier of the post. |
| `results[].author_username` | The handle of the account that posted the content. |
| `results[].author_follower_count` | The total number of accounts following the author. |
| `results[].posted_at` | The timestamp indicating when the post was shared, in UTC ISO 8601 format. |
| `results[].text` | The text content of the post. |
| `results[].like_count` | The total number of likes received by the post. |
| `results[].media[].url` | The direct URL to the full-size attached image or video. |

### Notes

- The limit parameter accepts integer values from 1 to 100, defaulting to 20.
- For subsequent pages, pass the next_page_token exactly as received while keeping other parameters unchanged.
- Tokens remain valid for 24 hours, and the final page leaves next_page_token empty or null.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/truth-social/trending.json`](../../../catalog/models/truth-social/trending.json) · Store page: https://www.sandbase.ai/model/truth-social/trending
