# V2EX Topic Comments API: pricing, parameters and code examples

`v2ex/comments` · data API · V2EX · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/v2ex.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=v2ex%2Fcomments#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

Get all replies from a specific V2EX discussion topic in chronological order using a topic URL or numeric ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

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
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("v2ex/comments", {
  "url": "https://www.v2ex.com/t/1264402"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "v2ex/comments", sandbase.Params{
	"url": "https://www.v2ex.com/t/1264402",
})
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
