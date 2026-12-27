# PTT Post Comments API: pricing, parameters and code examples

`ptt/comments` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fcomments#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

List comments on a specific PTT post in floor order. Filter entries by sentiment category or specific author username.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/comments", "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/comments', {'url': 'https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ptt/comments", {
  "url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ptt/comments", sandbase.Params{
	"url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html",
})
```

Same call via the path form: `POST /v1/api/ptt/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A PTT post link such as https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html, the url on post rows.  |
| `author_id` | string |  | Keep only this account's comments.  |
| `sentiment` | string |  | Keep one kind of comment: all (default), push, boo or arrow.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns comments from a single PTT post in chronological floor sequence, returning up to 50 items per page. It requires a PTT post URL and provides optional filters for comment sentiment and author ID. Subsequent pages are accessible by passing the next page token.

### Use cases

- Track community reactions and sentiment shifts across floor comments on a discussion thread.
- Isolate responses from a specific PTT user within long board discussions.
- Collect image links embedded within replies on a specific post.
- Audit negative feedback on announcements by filtering for boo comments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A PTT post link such as https://www.ptt.cc/bbs/Stock/M.1797856924.A.D53.html, the url on post rows. |
| `author_id` | string | No | Keep only this account's comments. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sentiment` | string | No | Keep one kind of comment: all (default), push, boo or arrow. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 50,
  "next_page_token": "pt1.yVKhG-w6u4yh10tAhzyNMO6_5cKvrLlywgLNaUOTuFZjvKWJEJ8fENogL4_lNXQc5ddQbX9eXoAJlc5QJm33XGg_RcO368ZWZyN7RYXcxYYQe5kKRy0sHd_YRb44g5rjdZa8gVKfkrCURfat9USzMUyBk...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ptt",
  "results": [
    {
      "author_id": "TAKEZOU",
      "community_name": "Stock",
      "floor_number": 1,
      "is_creator": false,
      "platform": "ptt",
      "post_arrow_count": 50,
      "post_boo_count": 23,
      "post_id": "M.1797856924.A.D53",
      "post_like_count": 69,
      "posted_at_label": "12/21 20:43",
      "rank": 1,
      "sentiment": "push",
      "tag": "推",
      "text": "才50%嗎 不是99%嗎",
      "total_comments": 142,
      "total_count": 142
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | The pagination token required to fetch the next page of comments. |
| `results[].author_id` | The username of the comment author. |
| `results[].floor_number` | The chronological sequence number of the comment on the post. |
| `results[].sentiment` | The classification of the comment as push, boo, or arrow. |
| `results[].tag` | The character tag displayed on the post for the comment type. |
| `results[].text` | The text content of the comment. |
| `results[].image_urls[]` | Image links found within the comment text. |
| `results[].posted_at_label` | The date and time label recorded for the comment. |
| `results[].total_comments` | The total number of comments present on the post. |

### Notes

- Provide the full post link in the url parameter.
- Each page returns up to 50 comments; pass next_page_token into page_token to fetch subsequent entries.
- The sentiment parameter accepts all, push, boo, or arrow to restrict returned items.
- The last page of results omits the next_page_token field.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/comments.json`](../../../catalog/models/ptt/comments.json) · Store page: https://www.sandbase.ai/model/ptt/comments
