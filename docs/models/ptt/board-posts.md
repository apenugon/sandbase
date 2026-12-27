# PTT Board Posts API: pricing, parameters and code examples

`ptt/board-posts` · data API · PTT · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ptt.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ptt%2Fboard-posts#inspect)

**Price:** from $0.019188 per run, depending on parameters · **Modes:** sync

List posts from a specified PTT board in reverse chronological order. It takes a board name or link and returns post metadata including titles, authors, categories, and push scores.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.019188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.019188)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/board-posts", "board": "Stock"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ptt/board-posts', {'board': 'Stock'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ptt/board-posts", {
  "board": "Stock"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ptt/board-posts", sandbase.Params{
	"board": "Stock",
})
```

Same call via the path form: `POST /v1/api/ptt/board-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board` | string | yes | A board name such as Stock or Gossiping, in any case, or a board link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This API retrieves recent posts from a designated PTT board, sorted newest first. It requires a board name or board URL and returns approximately 20 posts per page. For older posts, pagination relies on passing the returned token back to subsequent calls.

### Use cases

- Monitor breaking news discussions and community reactions on boards like Stock or Gossiping.
- Track trending discussion topics and user engagement metrics over time.
- Collect post titles, authors, and timestamps for natural language processing datasets.
- Feed an external reader or alert system with new threads from specific boards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ptt/board-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"board": "Stock"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | Yes | A board name such as Stock or Gossiping, in any case, or a board link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "board_posts",
  "count": 19,
  "next_page_token": "pt1.NaMUELwsE_9w7bedHwAZZk1LAO4GBfC6gL36kTbfDyFxNw5KdL6yGIYM238Fwe8gmeJgAlkKdRCAymllpMS_Wx2itNBfGv0UMgvsK_uM4RTljHUbarr-XM_svbYw25pdFzWErB0KG5EF9Hl9hZHBHiFlr...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ptt",
  "results": [
    {
      "author_id": "wangrg",
      "community_name": "Stock",
      "id": "M.1798357777.A.22C",
      "is_pinned": false,
      "is_reply": true,
      "platform": "ptt",
      "posted_at": "2026-12-27T07:49:37+00:00",
      "posted_date_label": "12/27",
      "push_score": 14,
      "push_score_label": "14",
      "rank": 1,
      "title": "Re: [新聞] 晶片管制可讓美AI領先中國8個月 專家:問題",
      "title_category": "新聞",
      "url": "https://www.ptt.cc/bbs/Stock/M.1798357777.A.22C.html"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier of the post. |
| `results[].title` | Full title text of the post. |
| `results[].title_category` | Bracketed tag categorized at the start of the title, such as news or discussion tags. |
| `results[].author_id` | User account ID of the post author. |
| `results[].posted_at` | Time the post was submitted, formatted in UTC. |
| `results[].push_score` | Net interaction score representing pushes minus boos as displayed on the board. |
| `results[].url` | Canonical web link pointing to the post. |
| `next_page_token` | Cursor token to supply in the subsequent request to fetch older posts. |

### Notes

- Input the board parameter as a case-insensitive board name or as a full board URL.
- Leave page_token empty for the first page, then pass next_page_token to retrieve the next batch of older posts.
- Pages generally return around 20 items, but the first page may contain pinned posts and vary in length.
- Post bodies and comment replies are not included in this listing.

### Pricing

$0.019188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ptt/board-posts.json`](../../../catalog/models/ptt/board-posts.json) · Store page: https://www.sandbase.ai/model/ptt/board-posts
