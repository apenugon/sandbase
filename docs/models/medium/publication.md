# Medium Publication Articles API: pricing, parameters and code examples

`medium/publication` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fpublication#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve articles from a specified Medium publication using its slug or URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=25 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(25.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fpublication#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fpublication#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/publication", "publication": "better-programming"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/publication', {'publication': 'better-programming'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/publication", {
  "publication": "better-programming"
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
	result, err := c.Run(ctx, "medium/publication", sandbase.Params{
		"publication": "better-programming",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/publication` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Provides a compatibility input for full author or publication URLs in user_posts and publication; required username or publication parameters must still be supplied. Returned post lists may include restricted posts…  |
| `limit` | integer |  | Rows to return, 1 to 25 (default 10). Billed per block of 10 rows. default `10`; range 1–25 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `publication` | string | yes | Specifies a Medium publication slug or full publication URL rather than an article title or author handle, expanding standalone slugs into medium.com/<publication>.  |

## Details

This API lists articles belonging to a designated Medium publication. It requires a publication slug or full URL as input and returns article metadata, engagement counts, and text previews. You can paginate through historical posts by supplying page tokens.

### Use cases

- Track article releases and core themes across specialized editorial outlets.
- Analyze reader engagement metrics such as likes and comments for different contributors.
- Extract article excerpts and preview text for research and content aggregation.
- Audit tag usage and posting frequency across industry-specific channels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/publication" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"publication": "better-programming"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `publication` | string | Yes | Specifies a Medium publication slug or full publication URL rather than an article title or author handle, expanding standalone slugs into medium.com/<publication>. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `url` | string | No | Provides a compatibility input for full author or publication URLs in user_posts and publication; required username or publication parameters must still be supplied. Returned post lists may include restricted posts without granting access to paywalled full text. |
| `limit` | integer | No | Rows to return, 1 to 25 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publication",
  "count": 10,
  "next_page_token": "pt1.P2r2Egr5697Xy1bDFTpCoZW37rjiKtYtccXPl5JCQ9ISDBf1Pfdu7mK28TWu56ZMaaA7iWXc41emwY5XJWZe8tQoLWkY52fOjb9plIzGP8uLCQWuaDjt2Vi82MwZon_xkswqykiAQWWUxNVEJ1gBS4cIj...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "author_name": "Tony Stubblebine",
      "author_url": "https://medium.com/@coachtony",
      "author_username": "coachtony",
      "comment_count": 45,
      "id": "bf37baef8f27",
      "image_url": "https://miro.medium.com/v2/resize:fit:1200/1*tKikPWjE4MZ5WgdfZuyvEg.png",
      "is_members_only": false,
      "like_count": 3049,
      "platform": "medium",
      "posted_at": "2023-11-10T18:18:10+00:00",
      "publication_name": "Better Programming",
      "reading_time_minutes": 6,
      "text": "I’m putting Better Programming on hiatus to make room for other programming publications.\nI get that this is a big pivot given that we switched to a new edit...",
      "title": "Let a thousand programming publications bloom.",
      "url": "https://medium.com/better-programming/let-a-thousand-programming-publications-bloom-bf37baef8f27"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of article records included in the current response. |
| `next_page_token` | Cursor string passed into subsequent requests to fetch the next set of results. |
| `results[].id` | Unique alphanumeric identifier for the article. |
| `results[].title` | Headline of the article. |
| `results[].author_username` | Account handle of the individual contributor. |
| `results[].like_count` | Total number of likes or claps recorded for the article. |
| `results[].comment_count` | Total number of direct responses to the article. |
| `results[].is_members_only` | Indicator showing whether complete access requires a platform membership. |
| `results[].reading_time_minutes` | Estimated time in minutes required to read the post. |
| `results[].text` | Full article body for recent public entries or an excerpt for older and restricted entries. |

### Notes

- The publication parameter accepts either a short slug or a complete publication URL.
- Full text is returned for the 10 most recent articles, while earlier entries contain a short summary.
- The limit parameter accepts integer values from 1 to 25 and defaults to 10.
- Pagination tokens remain valid for 24 hours and must be passed in page_token without changing other parameters.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 25 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/publication.json`](../../../catalog/models/medium/publication.json) · Store page: https://www.sandbase.ai/model/medium/publication
