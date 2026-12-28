# Hacker News Front Page Stories API: pricing, parameters and code examples

`hacker-news/front-page` · data API · Hacker News · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/hacker-news.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=hacker-news%2Ffront-page#inspect)

**Price:** $0.008166 per run in this example (actual price may vary) · **Modes:** sync

List the stories currently ranked on the Hacker News front page along with their scores, submission URLs, and comment counts. Accepts an optional pagination token to fetch additional pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008166 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008166)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=hacker-news%2Ffront-page#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=hacker-news%2Ffront-page#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hacker-news/front-page"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hacker-news/front-page', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("hacker-news/front-page", {});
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
	result, err := c.Run(ctx, "hacker-news/front-page", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/hacker-news/front-page` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint retrieves the active front page submissions from Hacker News in their current ranked order. Each entry includes metadata such as upvote count, author, submission link, and comment total. The query takes an optional pagination token for subsequent pages.

### Use cases

- Monitor top trending technology discussions and articles in real time.
- Track how stories climb or fall in rank throughout the day.
- Aggregate popular external links shared across the developer community.
- Display current top-ranked Hacker News discussions in an internal feed or dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hacker-news/front-page" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "front_page",
  "count": 30,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "hackernews",
  "results": [
    {
      "author_username": "ksec",
      "collected_at": "2026-12-27T14:52:27+00:00",
      "comment_count": 437,
      "external_url": "https://epoch.ai/data-insights/laptop-open-models-eci-gap",
      "id": "51062875",
      "platform": "hackernews",
      "posted_at": "2026-12-26T16:19:19+00:00",
      "rank": 1,
      "tags": [
        "story"
      ],
      "title": "Frontier AI arrives in laptop-sized open models approximately 11 months later",
      "upvote_count": 1102,
      "url": "https://news.ycombinator.com/item?id=51062875"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the submission on Hacker News. |
| `results[].title` | The headline of the submitted post. |
| `results[].rank` | The current position of the story on the front page, starting from 1. |
| `results[].url` | The direct web link to the discussion thread on Hacker News. |
| `results[].external_url` | The destination web address submitted with the post, if not a text-only item. |
| `results[].upvote_count` | The total number of points or upvotes the item has received. |
| `results[].comment_count` | The total number of comments associated with the post. |
| `results[].author_username` | The username of the user who submitted the item. |
| `results[].tags[]` | Labels classifying the submission, such as story or front_page. |
| `next_page_token` | The cursor value to retrieve the following page, or null if on the last page. |

### Notes

- Leave page_token out for the initial request, then pass next_page_token to fetch the next set of stories.
- Each response page returns up to 30 stories ordered sequentially by rank.
- When pagination reaches the final page, next_page_token returns null and pagination.has_more is false.

### Pricing

$0.008166 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hacker-news/front-page.json`](../../../catalog/models/hacker-news/front-page.json) · Store page: https://www.sandbase.ai/model/hacker-news/front-page
