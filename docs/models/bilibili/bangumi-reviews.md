# Bilibili Anime and Film Reviews API: pricing, parameters and code examples

`bilibili/bangumi-reviews` · data API · Bilibili · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bilibili.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bilibili%2Fbangumi-reviews#inspect)

**Price:** $0.003605 per run in this example (actual price may vary) · **Modes:** sync

Get featured short and long reviews for a Bilibili anime or film title using its media ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003605 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003605)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bilibili%2Fbangumi-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bilibili/bangumi-reviews", "media_id": "28229233"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bilibili/bangumi-reviews', {'media_id': '28229233'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bilibili/bangumi-reviews", {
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
	result, err := c.Run(ctx, "bilibili/bangumi-reviews", sandbase.Params{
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

Same call via the path form: `POST /v1/api/bilibili/bangumi-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `media_id` | string | yes | The media_id from bangumi_detail, the md form such as md28229233, or a link such as https://www.bilibili.com/bangumi/media/md28229233. It is not the season ID. A title that does not exist returns an empty result.  |
| `review_type` | string |  | all (default) for short and long reviews, short or long for one kind; up to 3 of each.  |

## Details

This endpoint returns the featured user reviews shown on a Bilibili bangumi or film page. It requires a media identifier or media page URL, with an optional filter for short or long review formats. The response includes review text, author details, individual ratings, watch progress markers, and aggregate title scores.

### Use cases

- Extract current audience sentiment and ratings for a specific anime series.
- Display sample user critiques alongside overall scores in a media tracking catalog.
- Inspect viewer progress milestones associated with individual user impressions.
- Compare featured short reviews against long-form evaluations for a film.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bilibili/bangumi-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"media_id": "28229233"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `media_id` | string | Yes | The media_id from bangumi_detail, the md form such as md28229233, or a link such as https://www.bilibili.com/bangumi/media/md28229233. It is not the season ID. A title that does not exist returns an empty result. |
| `review_type` | string | No | all (default) for short and long reviews, short or long for one kind; up to 3 of each. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bangumi_reviews",
  "count": 6,
  "platform": "bilibili",
  "results": [
    {
      "author_avatar_url": "https://i2.hdslb.com/bfs/face/2a5838ea3d57693c72c8f5ce7b919f6fcc4b1ed2.jpg",
      "author_id": "3493083786251057",
      "author_level": 5,
      "author_name": "飘巢",
      "bangumi_rating": 9.7,
      "bangumi_rating_count": 126122,
      "bangumi_title": "Re：从零开始的异世界生活 第二季 前半",
      "id": "50953427",
      "like_count": 0,
      "long_review_count": 266,
      "media_id": "28229233",
      "platform": "bilibili",
      "posted_at": "2026-12-26T21:53:20+00:00",
      "progress_label": "看到第2话",
      "rating": 10,
      "rating_scale": 10,
      "reply_count": 0,
      "review_type": "short",
      "season_id": "33802",
      "short_review_count": 38786,
      "text": "马上2027年了还有人看吗",
      "url": "https://www.bilibili.com/bangumi/media/md28229233/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of review entries returned in the response. |
| `results[].author_name` | Display name of the review author. |
| `results[].bangumi_rating` | Overall community rating of the anime or film. |
| `results[].bangumi_title` | Title of the anime or film series. |
| `results[].review_type` | Format of the entry, indicating whether it is a short or long review. |
| `results[].rating` | Numerical score assigned by the reviewer out of ten. |
| `results[].progress_label` | Viewing progress milestone reached by the reviewer at the time of review. |
| `results[].text` | Main body text of the review. |
| `results[].short_review_count` | Total count of short reviews recorded on Bilibili for this title. |
| `results[].long_review_count` | Total count of long reviews recorded on Bilibili for this title. |

### Notes

- Accepts numeric media IDs, md-prefixed identifiers like md28229233, or full Bilibili media URLs.
- Returns at most 3 short and 3 long reviews rather than a complete paginated list.
- Queries with non-existent media IDs return an empty results list.
- Media IDs are distinct from season IDs and cannot be used interchangeably.

### Pricing

$0.003605 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bilibili/bangumi-reviews.json`](../../../catalog/models/bilibili/bangumi-reviews.json) · Store page: https://www.sandbase.ai/model/bilibili/bangumi-reviews
