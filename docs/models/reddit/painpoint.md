# Reddit Topic Pain Point Analysis API: pricing, parameters and code examples

`reddit/painpoint` · data API · Reddit · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/reddit.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=reddit%2Fpainpoint#inspect)

**Price:** $0.108–$0.324 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Get pain point keywords, sentiment counts, and source discussions for any topic or product keyword on Reddit.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.108 |
| limit=5 | 0.108 |
| limit=15 | 0.324 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.108 * Math.ceil(Math.min(15.0, Math.max(1.0, (params.limit ?? 5) * 1.0)) / 5.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fpainpoint#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=reddit%2Fpainpoint#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "reddit/painpoint", "keyword": "standing desk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('reddit/painpoint', {'keyword': 'standing desk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("reddit/painpoint", {
  "keyword": "standing desk"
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
	result, err := c.Run(ctx, "reddit/painpoint", sandbase.Params{
		"keyword": "standing desk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/reddit/painpoint` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | How the discussions to analyze are picked: relevance (default), popular, top, newest or most_commented. Try top when a narrow keyword returns nothing.  |
| `limit` | integer |  | Rows to return, 1 to 15 (default 5). Billed per block of 5 rows. default `5`; range 1–15 |
| `keyword` | string | yes | A product or topic to research, such as standing desk. It is used to find Reddit discussions whose comments are then analyzed; it is not a comment search.  |

## Details

This endpoint analyzes comments from Reddit discussions matching a specified keyword. It returns an aggregated summary of common complaints and praise terms alongside the source discussion posts. Users provide a target search term and can customize sorting and result limits.

### Use cases

- Identify frequent product defects and customer complaints mentioned across niche subreddits.
- Track positive features and praise keywords to guide feature positioning.
- Discover which communities engage most frequently with specific product categories.
- Inspect top-ranked discussion threads to read detailed user feedback on competitors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/reddit/painpoint" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "standing desk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | A product or topic to research, such as standing desk. It is used to find Reddit discussions whose comments are then analyzed; it is not a comment search. |
| `sort` | string | No | How the discussions to analyze are picked: relevance (default), popular, top, newest or most_commented. Try top when a narrow keyword returns nothing. |
| `limit` | integer | No | Rows to return, 1 to 15 (default 5). Billed per block of 5 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "painpoint",
  "count": 5,
  "platform": "reddit",
  "results": [
    {
      "comments_collected": 91,
      "communities": [
        "battlestations"
      ],
      "negative_comment_count": 12,
      "pain_keywords": [
        {
          "count": 6,
          "word": "stand"
        }
      ],
      "platform": "reddit",
      "positive_comment_count": 45,
      "posts_analyzed": 5,
      "posts_scanned": 5,
      "praise_keywords": [
        {
          "count": 15,
          "word": "height"
        }
      ],
      "row_type": "summary"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].row_type` | Indicates whether the row represents an aggregated summary or an individual discussion post. |
| `results[].comments_collected` | Total count of user comments gathered and evaluated in the summary. |
| `results[].negative_comment_count` | Total number of comments classified as negative in the summary. |
| `results[].positive_comment_count` | Total number of comments classified as positive in the summary. |
| `results[].pain_keywords[].word` | Frequent complaint or issue term extracted from user comments. |
| `results[].pain_keywords[].count` | Frequency of the pain keyword across the evaluated comments. |
| `results[].praise_keywords[].word` | Frequent positive attribute or praise term extracted from user comments. |
| `results[].community` | Subreddit where the individual discussion post is located. |
| `results[].title` | Title of the analyzed Reddit post. |
| `results[].url` | Direct link to the analyzed Reddit discussion post. |

### Notes

- The keyword parameter searches for discussion posts to analyze rather than performing a raw comment search.
- The sort parameter accepts relevance, popular, top, newest, or most_commented.
- The limit parameter controls the number of returned rows and accepts values from 1 to 15 (default is 5).
- Setting sort to top can help surface discussions when narrow keywords return empty results.

### Pricing

$0.108 per block of 5 rows: the default 5 rows cost $0.108, up to 15 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/reddit/painpoint.json`](../../../catalog/models/reddit/painpoint.json) · Store page: https://www.sandbase.ai/model/reddit/painpoint
