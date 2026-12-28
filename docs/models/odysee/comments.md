# Odysee Video Comments API: pricing, parameters and code examples

`odysee/comments` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fcomments#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List comments and thread replies for an Odysee video using its unique video identifier.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/comments", "video_id": "6d23b22a90da23498de75dfc583e5f920460019c"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/comments', {'video_id': '6d23b22a90da23498de75dfc583e5f920460019c'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/comments", {
  "video_id": "6d23b22a90da23498de75dfc583e5f920460019c"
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
	result, err := c.Run(ctx, "odysee/comments", sandbase.Params{
		"video_id": "6d23b22a90da23498de75dfc583e5f920460019c",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | newest (default), popular or controversial.  |
| `video_id` | string | yes | The 40-character ID of the video, the id on search, category_videos or video results.  |
| `parent_id` | string |  | Read the replies to one comment: its id. Left out, top-level comments are returned.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns top-level comments or specific reply threads for an Odysee video. It requires a 40-character video ID and supports optional sorting and reply filtering. Results return in batches of 50 items per page.

### Use cases

- Analyze viewer sentiment and reactions on specific video uploads.
- Monitor discussions and user feedback on Odysee content.
- Extract structured comment threads for natural language processing models.
- Track engagement metrics like reply counts and tip support on individual comments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"video_id": "6d23b22a90da23498de75dfc583e5f920460019c"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `video_id` | string | Yes | The 40-character ID of the video, the id on search, category_videos or video results. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `parent_id` | string | No | Read the replies to one comment: its id. Left out, top-level comments are returned. |
| `sort` | string | No | newest (default), popular or controversial. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 50,
  "next_page_token": "pt1.ne1j9QkFItQLaFVrJvD84s6hTPH9jAI-h4L-nXQTa5bJIRqjqv6WM9JH-0BzGgAsibRC09QlihZIU_Y7ZZQMO1gb2WZOvxhcpKC-d_CC_w9IF1yFezWNYw6UrLPhm8hGUFZNarPhKnh20VNq00IQCOipk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "author_id": "0ae0b4873a1281c28a92779d0b37d83b32679d01",
      "author_name": "@Im-not-an-elephant,-man...",
      "author_url": "https://odysee.com/@Im-not-an-elephant,-man...:0ae0b4873a1281c28a92779d0b37d83b32679d01",
      "id": "92ea8042bef2ef706cd112efd4b87e29c93f09a1ded1ef35e700168eab79db49",
      "is_creator": false,
      "is_pinned": false,
      "platform": "odysee",
      "posted_at": "2026-12-26T19:56:18+00:00",
      "reply_count": 0,
      "support_amount": 0,
      "text": "off topic, as ever,  i heard RizLA are code for secret papers or documents that can get one to the Golden coast, \nbut, that said? what i want to know is? wha...",
      "total_count": 292,
      "video_id": "6d23b22a90da23498de75dfc583e5f920460019c"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of comment items included in the current page. |
| `next_page_token` | The token used to retrieve the next page of comments. |
| `pagination.has_more` | Indicates whether additional pages of comments are available. |
| `results[].author_name` | The display handle or username of the comment author. |
| `results[].id` | The unique identifier of the comment. |
| `results[].posted_at` | The timestamp indicating when the comment was posted, formatted in ISO 8601. |
| `results[].reply_count` | The total number of direct replies attached to the comment. |
| `results[].support_amount` | The amount of support credits pledged with the comment. |
| `results[].text` | The text content of the comment. |
| `results[].total_count` | The total number of comments across the entire video. |

### Notes

- Each call returns up to 50 comments, sorted by newest first by default unless sort is specified as popular or controversial.
- To read replies to a specific comment, set parent_id to that comment's id.
- For pagination, provide the next_page_token string into the page_token parameter on the subsequent call while keeping other parameters identical.
- The last page of comments does not contain a next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/comments.json`](../../../catalog/models/odysee/comments.json) · Store page: https://www.sandbase.ai/model/odysee/comments
