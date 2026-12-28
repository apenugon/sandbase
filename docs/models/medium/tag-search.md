# Medium Topic Search API: pricing, parameters and code examples

`medium/tag-search` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Ftag-search#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

Search Medium topics and tags matching a keyword query. Returns matching topic records with their follower counts, post counts, and URL slugs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ftag-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ftag-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/tag-search", "keyword": "ai"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/tag-search', {'keyword': 'ai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/tag-search", {
  "keyword": "ai"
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
	result, err := c.Run(ctx, "medium/tag-search", sandbase.Params{
		"keyword": "ai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/tag-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to find in topics, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns Medium topics and tags matching a specified search term. Each record includes the topic title, URL slug, total follower count, and total post count. Requests require a keyword query and support pagination via page tokens.

### Use cases

- Identify popular Medium tags within a specific niche by comparing follower counts and post counts.
- Retrieve valid tag slugs to query related Medium articles in secondary requests.
- Monitor topic volume and reader interest across emerging technology subjects.
- Build topic suggestion dropdowns for content categorization workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/tag-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "ai"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in topics, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag_search",
  "count": 10,
  "next_page_token": "pt1.9FY2jYO-j0_BZ7wQPRVwvbgNf6ok7GvWQKCWyqeAZjqpZKs64YdfsPvwsxixUR4oSf-5YHJKsb30SUZ7TKN4T1F2dJmw75L7IPamo1jxd0g_tlLJ0EE6j-rNLAfxNDTx4eh52WZLKJmWEiEReQPt1YprB...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "follower_count": 473,
      "platform": "medium",
      "post_count": 7629,
      "rank": 1,
      "slug": "airlines",
      "title": "Airlines",
      "url": "https://medium.com/tag/airlines"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of topic items returned in the current response page. |
| `next_page_token` | Cursor token to supply in the subsequent request to retrieve the next page. |
| `pagination.has_more` | Indicates whether additional pages of topic results exist. |
| `results[].title` | Display title of the Medium topic. |
| `results[].slug` | Identifier slug used in Medium tag paths. |
| `results[].follower_count` | Total number of user accounts following the topic. |
| `results[].post_count` | Total number of articles cataloged under this topic. |
| `results[].rank` | Relevance ranking position of the topic within the search results. |

### Notes

- The keyword parameter supports search strings up to 100 characters.
- Responses contain up to 10 topics per page for a maximum of 20 pages.
- To retrieve the next page, provide next_page_token as the page_token value while keeping the keyword unchanged.
- The final page of results contains no next_page_token.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/tag-search.json`](../../../catalog/models/medium/tag-search.json) · Store page: https://www.sandbase.ai/model/medium/tag-search
