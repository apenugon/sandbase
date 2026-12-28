# Bilibili Title Reviews API: pricing, parameters and code examples

`bilibili/bangumi-review-list` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-review-list#inspect)

**Price:** $0.015272 per run in this example (actual price may vary) · **Modes:** sync

List short or long user reviews for a specific Bilibili media title using its media identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015272 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015272)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-review-list#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-review-list#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-review-list", "media_id": "28229233"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-review-list', {'media_id': '28229233'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-review-list", {
  "media_id": "28229233"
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
	result, err := c.Run(ctx, "bilibili/bangumi-review-list", sandbase.Params{
		"media_id": "28229233",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bilibili/bangumi-review-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: hot (default) or latest. Keep it the same while you page.  |
| `media_id` | string | yes | The media_id from bangumi_index or bangumi_detail, the md form such as md28229233, or a link such as https://www.bilibili.com/bangumi/media/md28229233. It is not the season ID. A title nobody has reviewed returns an…  |
| `page_token` | string |  | Page token. Each page has 20 reviews and is one call. Leave it out for the first page, then pass back next_page_token as received, with the other parameters unchanged; it is absent after the last review.  |
| `review_type` | string |  | Which reviews: short (default) or long.  |

## Details

This API retrieves user reviews and ratings for Bilibili animation and media titles. It requires a media identifier and supports filtering by review length and sorting order. Each page delivers review texts, user scores, watch progress, and engagement counts.

### Use cases

- Analyze viewer sentiment and rating distributions for animated series.
- Track recent viewer feedback and episode reactions sorted by submission time.
- Extract popular and top-voted reviews to measure community consensus.
- Correlate reviewer drop-off points using recorded watch progress labels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-review-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"media_id": "28229233"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `media_id` | string | Yes | The media_id from bangumi_index or bangumi_detail, the md form such as md28229233, or a link such as https://www.bilibili.com/bangumi/media/md28229233. It is not the season ID. A title nobody has reviewed returns an empty result. |
| `page_token` | string | No | Page token. Each page has 20 reviews and is one call. Leave it out for the first page, then pass back next_page_token as received, with the other parameters unchanged; it is absent after the last review. |
| `review_type` | string | No | Which reviews: short (default) or long. |
| `sort` | string | No | Order: hot (default) or latest. Keep it the same while you page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_review_list",
  "count": 20,
  "next_page_token": "pt1.op1AMNG334SDR2Xoydv5odAeJxAHl1lxJlIX_bOs66JoDcY0KqIIyQd4vwbDaBIkGmDU0CA1kni5tX9-7L9XryibbDafKnpAFLXNxyDcyAU5zDd7XkwO091SQ52VvLoKO55dySX8TC3TeZzzTHXW8aT9N...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "bilibili",
  "results": [
    {
      "author_avatar_url": "https://i2.hdslb.com/bfs/face/2a5838ea3d57693c72c8f5ce7b919f6fcc4b1ed2.jpg",
      "author_id": "3493083786251057",
      "author_level": 5,
      "author_name": "飘巢",
      "id": "50953427",
      "like_count": 0,
      "media_id": "28229233",
      "platform": "bilibili",
      "posted_at": "2026-12-26T21:53:20+00:00",
      "posted_at_label": "20小时前",
      "progress_label": "看到第2话",
      "rating": 10,
      "rating_scale": 10,
      "reply_count": 0,
      "review_type": "short",
      "text": "马上2027年了还有人看吗",
      "url": "https://www.bilibili.com/bangumi/media/md28229233/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token used to request the next set of review records. |
| `pagination.has_more` | Indicates whether more pages of reviews are available. |
| `results[].id` | Unique identifier of the individual review. |
| `results[].author_name` | Username of the review author. |
| `results[].author_level` | Account level of the reviewer on Bilibili. |
| `results[].rating` | Score given by the user on the review rating scale. |
| `results[].progress_label` | Watch progress or episode number reached by the viewer at submission time. |
| `results[].text` | Written body text of the review. |
| `results[].like_count` | Total number of likes received by the review. |
| `results[].posted_at` | UTC timestamp of when the review was submitted. |

### Notes

- The media_id input accepts pure numeric IDs, 'md' prefixed strings, or complete Bilibili media URLs.
- Pagination yields 20 reviews per call; feed next_page_token into page_token on subsequent calls until absent.
- Titles with no submitted reviews return an empty results array.
- Keep sort set consistently to hot or latest throughout paginated calls to avoid duplicated items.

### Pricing

$0.015272 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-review-list.json`](../../../catalog/models/bilibili/bangumi-review-list.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-review-list
