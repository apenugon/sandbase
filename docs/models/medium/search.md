# Medium Story Search API: pricing, parameters and code examples

`medium/search` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fsearch#inspect)

**Price:** $0.023876 per run in this example (actual price may vary) · **Modes:** sync

Search Medium stories matching a keyword and retrieve article metadata including titles, excerpts, authors, and engagement counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.023876 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.023876)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/search", "keyword": "web scraping"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/search', {'keyword': 'web scraping'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/search", {
  "keyword": "web scraping"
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
	result, err := c.Run(ctx, "medium/search", sandbase.Params{
		"keyword": "web scraping",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to find in stories, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns Medium stories that match a specified query string, delivering up to 10 articles per page. It requires a search keyword and accepts an optional page token to retrieve subsequent pages. Each result contains story identifiers, author details, reading duration, and clap metrics.

### Use cases

- Track recent articles discussing specific technical topics or libraries.
- Collect article URLs and author IDs for content research workflows.
- Monitor story engagement metrics such as likes and voter counts around target keywords.
- Build reading lists filtered by specific search phrases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "web scraping"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in stories, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 10,
  "next_page_token": "pt1.xoj1Y-XAJf-YGOdmTsD10LAzyLGMPUxCF6dgaoq0EeSuhmXEcKwezOusxvGLsYZkKgSeJZ3ZGOmuqkI59Ib41l_H8NDtR1hu8NaMi7YDPRF6Sxy9K0bSbNjd1-NjSZEC1nP2Cy_3e3vdPtmY1A8saViP4...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "author_id": "7163df666fb0",
      "author_name": "purnasai gudikandula",
      "author_username": "purnasaigudikandula",
      "excerpt": "From Extractor to Web Agent: Understanding Any Website",
      "id": "a079639dc025",
      "is_members_only": false,
      "like_count": 1,
      "platform": "medium",
      "posted_at": "2026-12-15T04:41:58+00:00",
      "rank": 1,
      "reading_time_minutes": 11.78,
      "title": "Self-Healing Web Scraping System - Part 7",
      "url": "https://purnasaigudikandula.medium.com/web-agents-dont-need-bigger-models-they-need-a-map-of-the-page-part-7-a079639dc025",
      "voter_count": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of results returned in the current page. |
| `next_page_token` | Token passed into the next request to fetch the following page of results. |
| `pagination.has_more` | Flag indicating whether more pages of results are available. |
| `results[].id` | Unique identifier of the Medium story. |
| `results[].title` | Title of the story. |
| `results[].author_username` | Username handle of the story author. |
| `results[].like_count` | Total number of claps or likes received by the story. |
| `results[].reading_time_minutes` | Estimated reading duration in minutes. |
| `results[].url` | Full web address of the story. |

### Notes

- The keyword parameter accepts strings up to 100 characters.
- Results return up to 10 stories per page across at most 20 pages.
- Pass next_page_token into page_token with identical query parameters to fetch subsequent pages.
- Returned rows exclude comment counts, tags, and cover images.

### Pricing

$0.023876 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/search.json`](../../../catalog/models/medium/search.json) · Store page: https://www.sandbase.ai/model/medium/search
