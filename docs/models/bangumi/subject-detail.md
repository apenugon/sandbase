# Bangumi Subject Details API: pricing, parameters and code examples

`bangumi/subject-detail` · data API · Bangumi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bangumi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bangumi%2Fsubject-detail#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Look up comprehensive metadata for a Bangumi entry using a subject link or ID. Returns titles, categories, community scores, user tracking numbers, and release information.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bangumi%2Fsubject-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bangumi%2Fsubject-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bangumi/subject-detail", "url": "https://bgm.tv/subject/253"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bangumi/subject-detail', {'url': 'https://bgm.tv/subject/253'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bangumi/subject-detail", {
  "url": "https://bgm.tv/subject/253"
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
	result, err := c.Run(ctx, "bangumi/subject-detail", sandbase.Params{
		"url": "https://bgm.tv/subject/253",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bangumi/subject-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Bangumi subject link such as https://bgm.tv/subject/253 (bangumi.tv and chii.in links work too), or just the subject ID 253. Other forms are rejected before any charge.  |

## Details

This endpoint returns detailed information for works listed on Bangumi across anime, books, games, and music. It accepts a full Bangumi subject URL or just the numeric subject ID. The output includes ratings, site rankings, tags, summary text, and collection metrics.

### Use cases

- Displaying anime and game ratings alongside community scores on media tracking dashboards.
- Enriching local catalog databases with original titles, broadcast dates, and episode counts.
- Evaluating audience interest by checking wishlist, in-progress, and completed user counts.
- Verifying age-restriction status and media classifications for catalog filtering.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bangumi/subject-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://bgm.tv/subject/253"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Bangumi subject link such as https://bgm.tv/subject/253 (bangumi.tv and chii.in links work too), or just the subject ID 253. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "subject_detail",
  "platform": "bangumi",
  "results": {
    "collected_at": "2026-12-27T08:37:41+00:00",
    "cover_url": "https://lain.bgm.tv/pic/cover/l/c2/4c/253_jJJj9.jpg",
    "date": "1998-10-23",
    "doing_count": 4350,
    "done_count": 27837,
    "episode_count": 31,
    "id": "253",
    "intro": "2021年，随着超光速航行技术的实现，人类得以在太阳系范围内方便的自由移动，但是由于设计上的失误，这种技术引发了月球的爆炸，无数的月球碎片被吸引向地球，造成了空前绝后的大灾难。存活下来的人类逃离地球，并开始在太阳系各地建立家园。由于这次灾难，国家、政府等权利机构都极为不稳定、治安问题也成为了一个难题。为了在人力资...",
    "is_nsfw": false,
    "original_title": "カウボーイビバップ",
    "platform": "bangumi",
    "platform_label": "TV",
    "rank": 4,
    "rating": 9.1,
    "rating_count": 20000,
    "rating_scale": 10,
    "site_rank": 4,
    "tags": [
      "渡边信一郎"
    ],
    "title": "星际牛仔",
    "type": "anime",
    "url": "https://bgm.tv/subject/253",
    "wish_count": 12636
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the Bangumi subject. |
| `results.title` | The primary localized title of the subject, typically in Chinese when available. |
| `results.original_title` | The original language title of the subject. |
| `results.type` | The category of media, such as anime, book, music, game, or real. |
| `results.rating` | The community score evaluated on a scale up to 10. |
| `results.site_rank` | The overall standing of the work within the Bangumi ranking list. |
| `results.episode_count` | The total number of episodes or chapters released for the subject. |
| `results.tags[]` | A community-assigned label describing the creators, genres, or characteristics of the work. |
| `results.wish_count` | The total count of users who have added this subject to their plan-to-watch or reading list. |

### Notes

- The input accepts full URLs from bgm.tv, bangumi.tv, and chii.in, as well as standalone numeric IDs.
- The site_rank and rank values are null or omitted for subjects that do not have an active platform ranking.
- Requests using invalid URL patterns or unsupported domains fail input validation.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bangumi/subject-detail.json`](../../../catalog/models/bangumi/subject-detail.json) · Store page: https://www.sandbase.ai/model/bangumi/subject-detail
