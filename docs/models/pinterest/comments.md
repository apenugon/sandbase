# Pinterest Pin Comments API: pricing, parameters and code examples

`pinterest/comments` · data API · Pinterest · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinterest.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinterest%2Fcomments#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List user comments, feedback, and reaction metrics for a specified Pinterest pin using its thread ID or pin URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinterest%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinterest/comments", "thread_id": "3270831804748028928"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinterest/comments', {'thread_id': '3270831804748028928'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinterest/comments", {
  "thread_id": "3270831804748028928"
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
	result, err := c.Run(ctx, "pinterest/comments", sandbase.Params{
		"thread_id": "3270831804748028928",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinterest/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | The Pin: a Pin link with a numeric ID (/pin/<number>/) or the numeric ID. Pass either this or thread_id; for a row with an e1_ ID, pass its thread_id.  |
| `thread_id` | string |  | The thread_id from a Pin row (rows with an e1_ ID carry it too). Pass either this or url; it saves a lookup, so it is faster.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call.  |

## Details

This endpoint provides comment threads associated with a Pinterest pin, including commenter profiles, message bodies, like counts, and reply counts. Requests accept either a direct thread ID or a pin URL. Pagination tokens allow sequential retrieval of extended discussion threads.

### Use cases

- Analyze consumer sentiment and recurring themes within pin discussions.
- Track engagement metrics including like counts and reply counts for pin responses.
- Extract photos and reviews submitted by users under 'tried it' feedback entries.
- Identify active community contributors participating in pin conversations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinterest/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"thread_id": "3270831804748028928"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token unchanged, with the other parameters the same as on the first page. Each page counts as one call. |
| `thread_id` | string | No | The thread_id from a Pin row (rows with an e1_ ID carry it too). Pass either this or url; it saves a lookup, so it is faster. |
| `url` | string | No | The Pin: a Pin link with a numeric ID (/pin/<number>/) or the numeric ID. Pass either this or thread_id; for a row with an e1_ ID, pass its thread_id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 20,
  "next_page_token": "pt1.UL0otKQxIOO5GzijXnWuvLsSh7v3kWE_zgLzY4Ix1-CoKFgtysiMhIl7fNr9LsSKMGi3-VfPZiEEVZdnE2nP3u0NMQftjK0C0N4ZFD1rg4dWIxU5HPhIdYCX1bFqG609sP3DzCOJXPdt8cu2TeCFDktNH...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "pinterest",
  "results": [
    {
      "author_avatar_url": "https://s.pinimg.com/images/user/default_75.png",
      "author_id": "882072414425476295",
      "author_name": "Aytresand",
      "author_url": "https://www.pinterest.com/aytresand/",
      "author_username": "aytresand",
      "collected_at": "2026-12-27T18:15:00+00:00",
      "helpful_count": 2,
      "id": "3985764495557214208",
      "image_urls": [
        "https://i.pinimg.com/originals/77/57/c7/7757c7b05ded6495622dba35e8e1fa89.jpg"
      ],
      "is_edited": false,
      "is_hearted": false,
      "like_count": 164,
      "platform": "pinterest",
      "posted_at": "2026-10-28T19:50:38+00:00",
      "rank": 1,
      "reply_count": 72,
      "row_type": "tried_it",
      "text": "hey guys i’m a 12 year old nail tech ( gel x) yall have any tips and be honset are they good?"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Token used to fetch the subsequent page of comments in a multi-page thread. |
| `pagination.has_more` | Indicates whether additional pages of comments exist beyond the current response. |
| `results[].id` | The unique numerical identifier for the comment entry. |
| `results[].author_username` | The Pinterest handle of the account that posted the comment. |
| `results[].text` | The text content of the comment. |
| `results[].row_type` | The category of the entry, distinguishing standard comments from user reviews. |
| `results[].like_count` | The total number of likes received by the comment. |
| `results[].reply_count` | The total count of replies posted in response to the comment. |
| `results[].image_urls[]` | Image links attached by the user to their comment or review. |

### Notes

- Provide either thread_id or url; using thread_id is faster because it bypasses an internal URL lookup.
- For pins with e1_ IDs, pass the corresponding thread_id instead of a URL.
- Omit page_token on the initial request, then pass the returned next_page_token with identical parameters to navigate through pages.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinterest/comments.json`](../../../catalog/models/pinterest/comments.json) · Store page: https://www.sandbase.ai/model/pinterest/comments
