# Medium Story Responses API: pricing, parameters and code examples

`medium/comments` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fcomments#inspect)

**Price:** $0.025001 per run in this example (actual price may vary) · **Modes:** sync

Get up to 25 reader responses and engagement metrics for a Medium story using its URL or story ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/comments", "url": "649dc1c3f285"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/comments', {'url': '649dc1c3f285'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/comments", {
  "url": "649dc1c3f285"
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
	result, err := c.Run(ctx, "medium/comments", sandbase.Params{
		"url": "649dc1c3f285",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Medium story link, which ends in the story ID, or that ID alone, such as 62edea66ffa4. Other forms are rejected before any charge.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns reader responses for a specific Medium article, including comment text, author profiles, like counts, and reply totals. It requires a story URL or story ID. You can also supply an optional limit to cap the number of returned responses.

### Use cases

- Extract reader feedback and sentiment on technical tutorials or essays.
- Identify the most applauded comments and top contributors on a target article.
- Track reader questions and translation requests on popular blog posts.
- Monitor engagement counts and direct reply volumes across Medium articles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "649dc1c3f285"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Medium story link, which ends in the story ID, or that ID alone, such as 62edea66ffa4. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 25,
  "platform": "medium",
  "results": [
    {
      "article_id": "649dc1c3f285",
      "author_avatar_url": "https://miro.medium.com/v2/resize:fit:1200/0*OW8EfpTG69EBwW8A.",
      "author_id": "ffc58b87b842",
      "author_name": "Krzysztof Leszczyński",
      "author_username": "leszczynski.christopher",
      "id": "9d3e593e9291",
      "like_count": 89,
      "platform": "medium",
      "posted_at": "2018-05-09T11:14:50+00:00",
      "rank": 1,
      "reply_count": 1,
      "text": "Great tutorial! Easily describe most features without too much writing.",
      "total_count": 79,
      "voter_count": 19
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of response items returned in this call. |
| `results[].id` | The unique identifier of the response. |
| `results[].article_id` | The identifier of the parent Medium story. |
| `results[].author_name` | The display name of the user who posted the response. |
| `results[].author_username` | The username handle of the response author. |
| `results[].text` | The text content of the reader response. |
| `results[].like_count` | The total number of claps or likes received by the response. |
| `results[].reply_count` | The number of direct replies posted under this response. |
| `results[].total_count` | The total number of responses on the story. |
| `results[].posted_at` | The timestamp when the response was posted, in ISO 8601 format. |

### Notes

- Accepts either a full Medium story link ending in the story ID or the story ID string alone.
- Returns at most 25 responses in one call with no cursor or next page support.
- The limit parameter only caps the returned count and cannot fetch additional items.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/comments.json`](../../../catalog/models/medium/comments.json) · Store page: https://www.sandbase.ai/model/medium/comments
