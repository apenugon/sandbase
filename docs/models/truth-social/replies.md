# Truth Social User Replies API: pricing, parameters and code examples

`truth-social/replies` · data API · Truth Social · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/truth-social.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=truth-social%2Freplies#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List replies posted by a specific Truth Social account. Provide a username to inspect their reply history along with engagement statistics and parent post references.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=truth-social%2Freplies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=truth-social%2Freplies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "truth-social/replies", "username": "dbongino"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('truth-social/replies', {'username': 'dbongino'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("truth-social/replies", {
  "username": "dbongino"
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
	result, err := c.Run(ctx, "truth-social/replies", sandbase.Params{
		"username": "dbongino",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/truth-social/replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `username` | string | yes | The author whose own replies should be listed. It does not identify a post's full comment thread.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns a list of replies authored by a given Truth Social account rather than comments left on a post. It requires a target username and accepts optional pagination parameters. Each record includes text content, timestamps, engagement metrics, and references to the parent post.

### Use cases

- Track how a public figure interacts with other accounts across Truth Social.
- Analyze engagement metrics such as likes and reposts on an account's reply messages.
- Extract links and external references shared within an author's replies.
- Identify conversations by mapping replies back to their parent post IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/truth-social/replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "dbongino"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | The author whose own replies should be listed. It does not identify a post's full comment thread. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "replies",
  "count": 20,
  "next_page_token": "pt1.wapNwLqBysICg1mz2ihLAa0DyUsHGQzLj8k2520YiFXv5ne2EOzk2r4T3VActrgHw4YaHXhaKa8iSQijAPIVKe1Q6L4e8UA7g1Lslxxe6eF8ubFr08XdaV6NZRaqD6AepjvfauxbAFR62cg7pbopwRkls...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "truth_social",
  "results": [
    {
      "author_follower_count": 3541000,
      "author_id": "107804517036100106",
      "author_name": "Dan Bongino",
      "author_username": "dbongino",
      "author_verified": true,
      "id": "117208025084391245",
      "is_reply": true,
      "language": "en",
      "like_count": 303,
      "platform": "truth_social",
      "posted_at": "2026-09-03T16:22:11.193000+00:00",
      "reply_count": 13,
      "reply_to_account_id": "107804517036100106",
      "reply_to_id": "117208024587510454",
      "repost_count": 88,
      "text": "WATCH THE FULL EPISODE: https://rumble.com/v7f0wzy-conmen-lib-fake-maga-or-all-of-the-above-ep.-2588-08032026.html",
      "url": "https://truthsocial.com/@dbongino/117208025084391245"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the reply post. |
| `results[].text` | Plain text content of the reply. |
| `results[].posted_at` | Timestamp of when the reply appeared on the platform in ISO 8601 format. |
| `results[].reply_to_id` | Unique identifier of the post that received the reply. |
| `results[].reply_to_account_id` | Account identifier of the author who received the reply. |
| `results[].like_count` | Total count of likes on the reply. |
| `results[].repost_count` | Total count of reposts for the reply. |
| `results[].author_username` | Platform handle of the reply author. |
| `next_page_token` | Pagination token used to retrieve the next set of results. |

### Notes

- The username parameter identifies the author of the replies, not a specific post thread.
- The limit parameter controls row count per call, ranging from 1 to 100 with a default of 20.
- To retrieve subsequent pages, pass next_page_token into page_token while keeping all other parameters identical.
- Page tokens remain valid for 24 hours, and the final page contains no next_page_token.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/truth-social/replies.json`](../../../catalog/models/truth-social/replies.json) · Store page: https://www.sandbase.ai/model/truth-social/replies
