# Hongguo Short Drama Series Reviews API: pricing, parameters and code examples

`hongguo/series-reviews` · data API · Hongguo Short Drama · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hongguo-short-drama.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hongguo%2Fseries-reviews#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

Retrieve user reviews, ratings, and engagement metrics for a Hongguo drama series using its series ID or web link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hongguo%2Fseries-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hongguo/series-reviews", "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hongguo/series-reviews', {'url': 'https://hongguoduanju.com/detail?series_id=7703596559572667454'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hongguo/series-reviews", {
  "url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"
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
	result, err := c.Run(ctx, "hongguo/series-reviews", sandbase.Params{
		"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hongguo/series-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or…  |
| `page_token` | string |  | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart…  |

## Details

This endpoint returns paginated user reviews for an entire Hongguo short drama series, sorted in platform order. It provides review text, user scores out of 10, like counts, and reply counts. A series ID, desktop URL, or mobile share link is required to query the data.

### Use cases

- Monitor audience sentiment and reception for specific drama titles over time.
- Extract user rating scores to benchmark show performance across categories.
- Identify top-liked user feedback and recurring viewer opinions for market research.
- Track engagement volume by analyzing review counts, likes, and reply activity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hongguo/series-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://hongguoduanju.com/detail?series_id=7703596559572667454"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The series to read: its series ID (a long digit string, the id on search and toplist rows), a site link such as https://hongguoduanju.com/detail?series_id=7713932101447322649 or https://hongguoduanju.com/player/7713932101447322649, or a share link from the app such as https://novelquickapp.com/s/<code>/, alone or inside the full share text. Other forms are rejected. |
| `page_token` | string | No | Page token for search and toplist. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Search pages hold 10 series and chart pages 20, up to 5 pages per chart; each page is one call and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series_reviews",
  "count": 20,
  "next_page_token": "pt1.0ulw8_izLsdJL3BNFMdPXQyqfHONlEIc4B7e2G-eVIhBwU5yKmnfIMKwGjDKI7WVbyHeFP6U4NPV7YD0kuhvyDUAI7NrMXXyhS6lWTZDhMFQMN_srthR7rjK0BPo1Avm94GwK050klS850_0SRxFzkeRC...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "hongguo",
  "results": [
    {
      "author_avatar_url": "http://p3-reading-sign.fqnovelpic.com/novel-pic/b059942819ca2abb6b0e38371613ba48~tplv-s85hriknmn-jpeg-v1:144:0.jpeg?lk3s=9b9bd2b1&x-expires=1800901348&x-sign...",
      "author_name": "二狗子",
      "collected_at": "2026-12-27T08:40:10+00:00",
      "id": "7714199032513807166",
      "like_count": 454,
      "platform": "hongguo",
      "posted_at": "2026-12-01T07:55:38+00:00",
      "rank": 1,
      "reply_count": 51,
      "score": 10,
      "text": "别人修仙，是为了长生大道；我修仙，一开始只是为了冬天不露屁股，能有几亩地，再娶个腰粗腿壮、会干农活的媳妇。\n十三岁那年，我穿着破草鞋、吃着猪食，在雪地里捡到一只黄皮葫芦。它能让种子发芽、粮食变香，却没直接把我变成神仙。被大伯一家赶出门后，我仍得自己搭草棚、烤稻穗、扛锄头。现在回头看，那只葫芦给我的不只是仙缘，更是..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the individual review. |
| `results[].text` | Full text content of the user review. |
| `results[].score` | Numerical rating given by the user on a scale out of 10. |
| `results[].like_count` | Number of likes received by the review. |
| `results[].reply_count` | Number of direct comments and replies on the review. |
| `results[].posted_at` | Timestamp when the review was submitted, formatted in ISO 8601. |
| `results[].author_name` | Display name of the user who submitted the review. |
| `results[].author_avatar_url` | Direct URL to the review author's profile image. |
| `next_page_token` | Cursor token to supply as page_token in the next request to fetch subsequent reviews. |
| `pagination.has_more` | Boolean indicator showing whether additional pages of reviews are available. |

### Notes

- The url parameter accepts a numeric series ID, desktop drama URLs, or mobile app share links.
- Responses contain up to 20 reviews per page in default platform ranking order.
- To read subsequent pages, omit page_token on the first call and supply next_page_token on subsequent calls.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hongguo/series-reviews.json`](../../../catalog/models/hongguo/series-reviews.json) · Store page: https://www.sandbase.ai/model/hongguo/series-reviews
