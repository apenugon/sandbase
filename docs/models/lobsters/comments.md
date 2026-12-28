# Lobsters Story Comments API: pricing, parameters and code examples

`lobsters/comments` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Fcomments#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

Get all comments from a Lobsters story in page order using a story URL or short code.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/comments", "url": "https://lobste.rs/s/5kmyma"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/comments', {'url': 'https://lobste.rs/s/5kmyma'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/comments", {
  "url": "https://lobste.rs/s/5kmyma"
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
	result, err := c.Run(ctx, "lobsters/comments", sandbase.Params{
		"url": "https://lobste.rs/s/5kmyma",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Lobsters story link such as https://lobste.rs/s/5kmyma, with or without the title part, or just the short code 5kmyma. Other forms are rejected.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns every comment from a designated Lobsters discussion thread without pagination. It requires a story URL or its alphanumeric identifier, with an optional limit to restrict the total number of items returned. Responses contain plain text and HTML versions of each comment, author metadata, vote counts, and thread nesting information.

### Use cases

- Archive conversation threads from technical discussions on Lobsters stories.
- Analyze community feedback and sentiment regarding specific technology submissions.
- Map discussion trees by linking parent and child comment identifiers.
- Track engagement metrics and top-voted perspectives on popular links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://lobste.rs/s/5kmyma"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Lobsters story link such as https://lobste.rs/s/5kmyma, with or without the title part, or just the short code 5kmyma. Other forms are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 49,
  "platform": "lobsters",
  "results": [
    {
      "author_username": "polyfloyd",
      "collected_at": "2026-12-27T08:40:52+00:00",
      "depth": 0,
      "id": "usgmjb",
      "platform": "lobsters",
      "post_comment_count": 48,
      "post_id": "5kmyma",
      "posted_at": "2026-12-01T17:59:48+00:00",
      "rank": 1,
      "text": "Another useful marker is that LLMs, at least the ones I have used, tend to leave traces of the process used to reach the objective in the resulting code.\r\n\r\n...",
      "text_html": "<p>Another useful marker is that LLMs, at least the ones I have used, tend to leave traces of the process used to reach the objective in the resulting code.<...",
      "upvote_count": 79
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of comments returned in the response. |
| `results[].id` | The unique short code identifier for the comment. |
| `results[].parent_id` | The identifier of the comment being replied to, included only on replies. |
| `results[].author_username` | The username of the account that posted the comment. |
| `results[].depth` | The nesting level of the comment within the thread structure. |
| `results[].text` | The plain text body of the comment. |
| `results[].text_html` | The HTML formatted body of the comment. |
| `results[].upvote_count` | The number of upvotes the comment has received. |
| `results[].post_comment_count` | The total number of comments present on the story. |

### Notes

- The url parameter accepts full Lobsters story links with or without title slugs, or just the story short code.
- All comments are returned in a single call in page display order without pagination.
- The limit parameter caps the returned list to a set maximum without altering the source query.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/comments.json`](../../../catalog/models/lobsters/comments.json) · Store page: https://www.sandbase.ai/model/lobsters/comments
