# Juejin Recommended Articles API: pricing, parameters and code examples

`juejin/articles` · data API · Juejin · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/juejin.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=juejin%2Farticles#inspect)

**Price:** from $0.021584 per run, depending on parameters · **Modes:** sync

List recommended articles from Juejin's main feed with rank, engagement metrics, and author details using cursor-based pagination.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.021584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.021584)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "juejin/articles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('juejin/articles', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("juejin/articles", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "juejin/articles", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/juejin/articles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

This endpoint returns recommended articles from Juejin, providing up to 18 items per page alongside their titles, excerpts, tags, and interaction counts. No inputs are required for the initial page, while subsequent pages require passing the returned next page token. Because recommendations frequently repeat across pages, items should be deduplicated by article ID.

### Use cases

- Track trending developer topics and popular software engineering discussions.
- Monitor engagement metrics such as views, likes, and bookmarks across top platform content.
- Discover influential tech authors and their latest popular articles.
- Aggregate technical article excerpts and metadata for automated developer digests.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/juejin/articles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold up to 18 articles; this is a recommendation feed, so pages can repeat articles: dedupe by id. Paging usually ends after three or four pages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "articles",
  "count": 18,
  "next_page_token": "pt1.DwA-xg5BTmAXMLAOw7rzxU6z9Rq-pz5-w8vaB-E39Xb4hA33CItMXogJqbUJSY2ybHihe7zHRnCGULFHJumz9W46qfMvc_c6-taLagA7FRQka7rirZCbb4Tfdk4xn4JfKydhX8mCQtRbqRQ0d1546CAQ1...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "juejin",
  "results": [
    {
      "author_id": "2955079655907879",
      "author_name": "狗头大军之江苏分军",
      "bookmark_count": 99,
      "collected_at": "2026-12-27T08:40:42+00:00",
      "comment_count": 164,
      "cover_url": "https://p3-xtjj-sign.byteimg.com/tos-cn-i-73owjymdk6/83dfdf4010c4471a9c74841e1da6bf9c~tplv-73owjymdk6-jj-mark-v1:0:0:0:0:5o6Y6YeR5oqA5pyv56S-5Yy6IEAg54uX5aS0...",
      "excerpt": "本帅背景介绍 我大概是2024年毕业的，大学是在南京上的。今年9月份，我刚好25岁。 今年4月份左右，我开始和公司谈离职。因为一些原因，公司当时没有正式让我离开。后来我的人虽然已经不怎么去公司了，但还",
      "id": "7714118505072017408",
      "like_count": 205,
      "platform": "juejin",
      "posted_at": "2026-12-01T07:53:58+00:00",
      "rank": 1,
      "tags": [
        "后端"
      ],
      "title": "前端转行干能干什么？我转行试了下（被迫）",
      "url": "https://juejin.cn/post/7714118505072017408",
      "view_count": 29166
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of article items returned in the current page. |
| `next_page_token` | The cursor string to pass into the next request to fetch the subsequent page of articles. |
| `pagination.has_more` | Indicates whether additional pages are available in the feed. |
| `results[].id` | Unique identifier for the article, used for deduplication. |
| `results[].rank` | The numeric position of the article in the recommendation feed, starting at 1. |
| `results[].title` | The headline title of the article. |
| `results[].excerpt` | A short summary or opening snippet of the article content. |
| `results[].author_name` | The display name of the article's author. |
| `results[].view_count` | Total number of times the article has been viewed. |
| `results[].tags[]` | Category and topic tags assigned to the article. |

### Notes

- Omit page_token to fetch the initial page, then pass next_page_token exactly as received for subsequent calls.
- Each page returns up to 18 items, and pagination typically concludes after three or four pages when next_page_token becomes null.
- Because this is a recommendation feed, articles may appear across multiple pages and should be deduplicated by id.

### Pricing

$0.021584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/juejin/articles.json`](../../../catalog/models/juejin/articles.json) · Store page: https://www.sandbase.ai/model/juejin/articles
