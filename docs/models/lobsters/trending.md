# Lobsters Trending Stories API: pricing, parameters and code examples

`lobsters/trending` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Ftrending#inspect)

**Price:** from $0.001188 per run, depending on parameters · **Modes:** sync

List hot stories from the Lobsters front page in current site order using an optional pagination token.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/trending', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("lobsters/trending", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "lobsters/trending", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/lobsters/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for trending, latest_posts and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping tag the same on tag_posts. Pages hold up to 25…  |

## Details

This endpoint retrieves current front page stories from Lobsters ranked by site popularity. Results provide story titles, discussion URLs, external links, community tags, net vote scores, and author usernames. An optional token allows sequential retrieval of additional pages.

### Use cases

- Track top-ranked technology discussions and articles featured on the Lobsters front page.
- Monitor community engagement metrics such as net vote counts and comment totals.
- Aggregate submitted links and tags to identify rising developer topics.
- Archive front page stories and submission metadata for historical topic analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for trending, latest_posts and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping tag the same on tag_posts. Pages hold up to 25 stories and each is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 25,
  "next_page_token": "pt1.XEi8R2QftaAWyiXdpZAygp8Lis3lBwR8b_QF8Uan07rx32dZdhqtyyf4f6WE_SHJ70wfb4fa7Upmuz-lhqaiPAXzzIImvZt2WkutFaOcBuf92c8LnTqwOd6uPAxgtBoanBe8rOFGULOSVk_jPJznsyR0r...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lobsters",
  "results": [
    {
      "author_username": "lorddimwit",
      "collected_at": "2026-12-27T08:40:50+00:00",
      "comment_count": 4,
      "id": "siyepb",
      "links": [
        "https://www.media.mit.edu/projects/non-overlapping-floral-patterns/overview/"
      ],
      "platform": "lobsters",
      "posted_at": "2026-12-26T19:56:57+00:00",
      "rank": 1,
      "tags": [
        "art"
      ],
      "title": "Filling Arbitrary Shapes with Non-Overlapping Procedural Floral Patterns",
      "upvote_count": 63,
      "url": "https://lobste.rs/s/siyepb/filling_arbitrary_shapes_with_non"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | Headline of the story. |
| `results[].url` | Web address for the story's discussion page on Lobsters. |
| `results[].links[]` | External web addresses submitted with the story. |
| `results[].author_username` | Account username of the submitter. |
| `results[].upvote_count` | Net vote score of the submission, calculated as upvotes minus downvotes. |
| `results[].comment_count` | Total number of comments posted to the story. |
| `results[].tags[]` | Category tags assigned to the submission. |
| `results[].posted_at` | Submission timestamp in ISO 8601 format. |
| `next_page_token` | Token to pass as page_token in the next call to retrieve the following page. |

### Notes

- Each page yields up to 25 stories.
- Omit page_token on the first call, then pass next_page_token exactly as received for subsequent calls.
- The final page contains no next_page_token value.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/trending.json`](../../../catalog/models/lobsters/trending.json) · Store page: https://www.sandbase.ai/model/lobsters/trending
