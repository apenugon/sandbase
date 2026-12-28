# GitHub Repository Discussions API: pricing, parameters and code examples

`github/repository-discussions` · data API · GitHub · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/github.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=github%2Frepository-discussions#inspect)

**Price:** $0.06 per run in this example (actual price may vary) · **Modes:** sync

List discussions from a GitHub repository, with optional category filtering and pagination support.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.06 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.06)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=github%2Frepository-discussions#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=github%2Frepository-discussions#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "github/repository-discussions", "url": "https://github.com/vercel/next.js"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('github/repository-discussions', {'url': 'https://github.com/vercel/next.js'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("github/repository-discussions", {
  "url": "https://github.com/vercel/next.js"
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
	result, err := c.Run(ctx, "github/repository-discussions", sandbase.Params{
		"url": "https://github.com/vercel/next.js",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/github/repository-discussions` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A GitHub repository link such as https://github.com/vercel/next.js, or owner/repo.  |
| `category` | string |  | Keep one category, written as in the discussion links, such as ideas or show-and-tell.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns community discussions hosted on a target GitHub repository. It takes a repository URL or slug, an optional category slug to narrow the topics, and an optional token for navigating subsequent pages. Repositories without a Discussions tab yield an empty results list.

### Use cases

- Monitor user feedback and feature suggestions submitted to open-source project discussions.
- Track unanswered community questions across specific repository categories like Q&A.
- Archive historical discussion threads, author usernames, and engagement counts for project analytics.
- Identify trending repository topics by comparing upvote and comment totals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/github/repository-discussions" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://github.com/vercel/next.js"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A GitHub repository link such as https://github.com/vercel/next.js, or owner/repo. |
| `category` | string | No | Keep one category, written as in the discussion links, such as ideas or show-and-tell. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "repository_discussions",
  "count": 25,
  "next_page_token": "pt1.ey1yia4GpSkhYBKsosvjZkGHILtTvIwpuCbYduPgAx6c8avLhSY1KSJVlOdEz3Y9jrHzXa2XW4Zq5Qpkz5kaDllgWqhfupSoj-HGZz68uAntYa65FgIBSuowdwGcXHBqsp2p_7zfWZ9HaFKqCZfX7amhP...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "github",
  "results": [
    {
      "author_username": "25mohit",
      "comment_count": 0,
      "is_answered": false,
      "number": 103940,
      "platform": "github",
      "posted_at": "2026-12-27T14:21:57+00:00",
      "rank": 1,
      "repository": "vercel/next.js",
      "title": "Catch SEO regressions in Next.js before deploying",
      "upvote_count": 1,
      "url": "https://github.com/vercel/next.js/discussions/103940"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of discussion items returned in the current page. |
| `next_page_token` | A pagination token to pass as page_token in the next request to fetch the following set of results. |
| `pagination.has_more` | Indicates whether additional pages of discussions exist. |
| `results[].author_username` | The GitHub username of the account that started the discussion. |
| `results[].comment_count` | The total count of comments and replies on the discussion. |
| `results[].is_answered` | Whether the discussion has an accepted answer. |
| `results[].number` | The sequential number identifying the discussion thread within the repository. |
| `results[].posted_at` | The timestamp when the discussion was opened, in ISO 8601 format. |
| `results[].title` | The headline or subject line of the discussion. |
| `results[].upvote_count` | The total number of upvotes the discussion received. |

### Notes

- The url parameter accepts full links like https://github.com/vercel/next.js or repository slugs formatted as owner/repo.
- Repositories with the Discussions feature disabled return an empty list in results.
- To retrieve the next page, pass next_page_token into page_token while keeping all other query arguments identical.
- The final page of results omits the next_page_token field.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/github/repository-discussions.json`](../../../catalog/models/github/repository-discussions.json) · Store page: https://www.sandbase.ai/model/github/repository-discussions
