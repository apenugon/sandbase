# Medium Posts by Tag API: pricing, parameters and code examples

`medium/tag` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Ftag#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List articles categorized under a specific Medium topic tag. Provide a tag slug to retrieve article titles, excerpts, author details, and engagement metrics.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=25 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(25.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ftag#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ftag#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/tag", "tag": "software-engineering"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/tag', {'tag': 'software-engineering'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/tag", {
  "tag": "software-engineering"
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
	result, err := c.Run(ctx, "medium/tag", sandbase.Params{
		"tag": "software-engineering",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/tag` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | Specifies the Medium topic tag slug (such as machine-learning), which strips leading # symbols, converts text to lowercase, and replaces spaces with hyphens. It does not perform arbitrary full-text searches.  |
| `limit` | integer |  | Rows to return, 1 to 25 (default 10). Billed per block of 10 rows. default `10`; range 1–25 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint retrieves stories cataloged under a designated topic tag on Medium. Requests require a normalized tag slug and accept optional pagination tokens and result limits. Output includes post identifiers, author profiles, timestamps, reading times, and associated tags.

### Use cases

- Track recent articles and discussions across specific subject areas such as software engineering or data science.
- Discover active authors and frequent contributors within niche technical topics.
- Feed topic-specific editorial summaries into internal curation platforms and RSS readers.
- Analyze secondary tags paired with target topics to map related themes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/tag" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "software-engineering"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | Specifies the Medium topic tag slug (such as machine-learning), which strips leading # symbols, converts text to lowercase, and replaces spaces with hyphens. It does not perform arbitrary full-text searches. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 25 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag",
  "count": 10,
  "next_page_token": "pt1.e8KFNoNo4E3d3-7eWJogvRvkosLjhy6gGxJ-mLSJalsifsaJM6HVBEgfsZ1s-0OZ2jX2fbRKRYm_HSwtRm1pf6s-9QKTWvNWO1NFyjzD9vFxrK_cL4Ka_xhqSwjV54c0cfjiBp72ijp1x6NyxIMGy9eux...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "author_name": "Aditi Mishra",
      "author_url": "https://medium.com/@aditimishra_541",
      "author_username": "aditimishra_541",
      "comment_count": 0,
      "id": "b52f2ba905ba",
      "image_url": "https://miro.medium.com/v2/resize:fit:1200/1*7Gqn7k_D4mrd4pJmbErL7Q.png",
      "is_members_only": false,
      "like_count": 0,
      "platform": "medium",
      "posted_at": "2026-12-27T00:00:00+00:00",
      "reading_time_minutes": 6,
      "tags": [
        "database"
      ],
      "text": "Sorted sets, B+ trees, and the memory bill, explained simply\n\nThink of a game leaderboard.\nEvery player has a score.\nThe board keeps everyone in score order....",
      "title": "Why Valkey stopped using skiplists for large sorted sets",
      "url": "https://medium.com/@aditimishra_541/why-valkey-stopped-using-skiplists-for-large-sorted-sets-b52f2ba905ba"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of articles returned in the current response. |
| `next_page_token` | Opaque string passed into subsequent requests to fetch the next page. |
| `pagination.has_more` | Indicates whether additional result pages remain available. |
| `results[].id` | Unique alphanumeric identifier assigned to the Medium article. |
| `results[].title` | Headline of the article. |
| `results[].author_username` | Profile username of the account that authored the article. |
| `results[].posted_at` | Timestamp indicating when the post became available in ISO 8601 format. |
| `results[].reading_time_minutes` | Estimated duration in minutes needed to read the post. |
| `results[].tags[]` | List of topic tags attached to the article. |
| `results[].url` | Direct URL to access the article on Medium. |

### Notes

- The tag parameter must be formatted as a slug using lowercase letters with hyphens instead of spaces, excluding leading hash symbols.
- Pagination tokens remain valid for 24 hours and must be supplied alongside unchanged query parameters.
- The limit parameter controls the batch size between 1 and 25 results, with a default of 10.
- Certain attributes such as like_count, comment_count, reading_time_minutes, is_members_only, and image_url can be omitted on some results.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 25 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/tag.json`](../../../catalog/models/medium/tag.json) · Store page: https://www.sandbase.ai/model/medium/tag
