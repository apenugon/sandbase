# Pinterest Comment Replies API: pricing, parameters and code examples

`pinterest/comment-replies` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fcomment-replies#inspect)

**Price:** $0.048 per run in this example (actual price may vary) · **Modes:** sync

List replies to a specific Pinterest comment using its comment ID. Returns reply message text, author profile metadata, posting dates, and engagement counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.048 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fcomment-replies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fcomment-replies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/comment-replies", "comment_id": "3985764495557214208"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/comment-replies', {'comment_id': '3985764495557214208'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/comment-replies", {
  "comment_id": "3985764495557214208"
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
	result, err := c.Run(ctx, "pinterest/comment-replies", sandbase.Params{
		"comment_id": "3985764495557214208",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/comment-replies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `comment_id` | string | yes | The id of a comments row (a numeric string). A row whose reply_count is 0 has no replies.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint retrieves the threaded replies posted under a specific Pinterest comment. It requires a numeric comment identifier and supports cursor-based pagination using page tokens. Each result includes the reply message, author information, timestamps, and like counts.

### Use cases

- Analyze user sentiment and follow-up discussions on pin comments.
- Track customer inquiries or feedback posted in response to top-level comments.
- Identify engaged community members participating in ongoing comment threads.
- Archive full conversation threads from specific pins for compliance records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/comment-replies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"comment_id": "3985764495557214208"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `comment_id` | string | Yes | The id of a comments row (a numeric string). A row whose reply_count is 0 has no replies. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comment_replies",
  "count": 20,
  "next_page_token": "pt1.0w2BS0DHZooQN7JVYQgtMGSnwifNZTpM3e62o1YRq7BzuTxZrF-7lzTsYEyRbcbc800JN2GVcOybVzwXZKwYtEd9cdpkqw-O7nWwqsZhd9B18CB-coy3k1kG2OZ9b1Uf32fT7HC0k5hznzCkjqC3gwZaD...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "author_avatar_url": "https://i.pinimg.com/75x75_RS/06/d6/2a/06d62ac63ee1bbc6de631a88a21be12d.jpg",
      "author_id": "255227641291857176",
      "author_name": "Lennox Lynn",
      "author_url": "https://www.pinterest.com/lennilynn14/",
      "author_username": "lennilynn14",
      "collected_at": "2026-12-27T18:15:04+00:00",
      "id": "4156221995174162112",
      "like_count": 0,
      "platform": "pinterest",
      "posted_at": "2026-12-26T14:57:47+00:00",
      "rank": 1,
      "reply_count": 0,
      "row_type": "comment",
      "text": "Heyyyyy im a 12 year old nail tech to i do gel x and acerlycs sorry if i spelled that wrong and your nails are very good ive done that set before to! and it ..."
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of replies returned in the current response. |
| `next_page_token` | The pagination token used to retrieve the next set of replies. |
| `pagination.has_more` | Whether additional pages of replies exist for this comment. |
| `results[].id` | The unique identifier of the reply comment. |
| `results[].text` | The text content of the reply. |
| `results[].author_username` | The Pinterest username of the person who posted the reply. |
| `results[].author_id` | The unique user ID of the reply author. |
| `results[].posted_at` | The UTC timestamp when the reply was originally posted. |
| `results[].like_count` | The number of likes on the reply. |

### Notes

- Provide the comment ID as a numeric string in the comment_id parameter.
- Comments with a reply_count of 0 will return no reply items.
- Omit page_token for the initial request, then provide the returned next_page_token on subsequent requests to step through pages.

### Pricing

$0.048 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/comment-replies.json`](../../../catalog/models/pinterest/comment-replies.json) · Store page: https://www.sandbase.ai/model/pinterest/comment-replies
