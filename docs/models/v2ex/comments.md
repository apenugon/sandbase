# V2EX Topic Comments API: pricing, parameters and code examples

`v2ex/comments` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Fcomments#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Get all replies from a specific V2EX discussion topic in chronological order using a topic URL or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=v2ex%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "v2ex/comments", "url": "https://www.v2ex.com/t/1264402"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('v2ex/comments', {'url': 'https://www.v2ex.com/t/1264402'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("v2ex/comments", {
  "url": "https://www.v2ex.com/t/1264402"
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
	result, err := c.Run(ctx, "v2ex/comments", sandbase.Params{
		"url": "https://www.v2ex.com/t/1264402",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/v2ex/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A V2EX topic link such as https://www.v2ex.com/t/1264402, with or without a #reply part, or just the number 1264402. Other forms are rejected.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves the complete list of comments for a single V2EX forum thread. It requires a topic URL or topic ID, and accepts an optional limit parameter to trim the number of items returned. Results are returned in ascending chronological order in a single response.

### Use cases

- Analyze community sentiment and feedback across specific V2EX forum discussions.
- Archive entire comment threads from technical discussions for offline records.
- Extract community recommendations on software tools and development setups.
- Monitor response volume and interaction patterns on designated forum topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/v2ex/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.v2ex.com/t/1264402"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A V2EX topic link such as https://www.v2ex.com/t/1264402, with or without a #reply part, or just the number 1264402. Other forms are rejected. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 176,
  "platform": "v2ex",
  "results": [
    {
      "author_avatar_url": "https://cdn.v2ex.com/gravatar/f8a9068e8c7cc6397bf055b4bd707db1?s=73&d=retro",
      "author_id": "779718",
      "author_username": "Haller",
      "collected_at": "2026-12-27T08:46:52+00:00",
      "id": "18383550",
      "platform": "v2ex",
      "post_comment_count": 176,
      "posted_at": "2026-12-14T01:08:33+00:00",
      "rank": 1,
      "text": "恭喜！请问是怎么考量的呢？多少钱落地的？目前也在考虑买车",
      "topic_id": "1264402"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of reply items returned in the response array. |
| `results[].id` | Unique identifier of the comment. |
| `results[].topic_id` | Identifier of the parent discussion topic. |
| `results[].author_username` | Username of the member who posted the reply. |
| `results[].author_id` | Numeric user identifier of the reply author. |
| `results[].text` | Raw text content of the reply. |
| `results[].posted_at` | ISO 8601 timestamp indicating when the comment was posted. |
| `results[].rank` | Sequential floor number of the reply within the topic thread. |
| `results[].post_comment_count` | Total number of replies associated with the parent topic. |

### Notes

- Accepts a full topic URL (such as https://www.v2ex.com/t/1264402, with or without a fragment) or a numeric topic ID.
- All replies are delivered in a single call sorted from oldest to newest with no pagination.
- The optional limit parameter caps the returned list length and does not alter how comments are fetched.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/v2ex/comments.json`](../../../catalog/models/v2ex/comments.json) · Store page: https://www.sandbase.ai/model/v2ex/comments
