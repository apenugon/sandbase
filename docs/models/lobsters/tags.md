# Lobsters Tag Directory API: pricing, parameters and code examples

`lobsters/tags` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Ftags#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List all topic tags on Lobsters with metadata including descriptions, categories, and permission flags. An optional limit parameter truncates the number of returned records.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/tags"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/tags', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("lobsters/tags", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "lobsters/tags", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/lobsters/tags` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns every topic tag registered on Lobsters along with its classification, web address, and system flags. Requests require no parameters by default and return the full collection of tags. An optional limit parameter can restrict the number of entries returned.

### Use cases

- Discover active topic tags to filter story feeds or search queries.
- Group community discussions by broad categories such as languages, culture, and genres.
- Identify privileged or media-only tags to handle specialized story types.
- Populate tag selection menus in external Lobsters reader applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/tags" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tags",
  "count": 117,
  "platform": "lobsters",
  "results": [
    {
      "category": "languages",
      "collected_at": "2026-12-27T08:40:56+00:00",
      "description": "Ruby programming",
      "id": "ruby",
      "is_active": true,
      "is_media": false,
      "is_privileged": false,
      "name": "ruby",
      "platform": "lobsters",
      "rank": 1,
      "url": "https://lobste.rs/t/ruby"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of tags returned in the response. |
| `results[].id` | Unique slug identifier for the tag. |
| `results[].name` | Tag name used for tag-based query filtering. |
| `results[].description` | Brief summary of topics covered by the tag. |
| `results[].category` | Classification category assigned to the tag. |
| `results[].is_active` | Flag indicating whether the tag is currently available for use. |
| `results[].is_media` | Flag indicating if the tag is designated for media links. |
| `results[].is_privileged` | Flag indicating whether the tag requires special account privileges. |
| `results[].rank` | Numerical sort order position of the tag. |
| `results[].url` | Web address of the tag's dedicated page on Lobsters. |

### Notes

- Omitting the limit parameter returns every tag in a single call.
- If specified, limit must be an integer of 1 or greater and only truncates the returned list.
- The name field matches the exact string accepted by tag-specific post endpoints.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/tags.json`](../../../catalog/models/lobsters/tags.json) · Store page: https://www.sandbase.ai/model/lobsters/tags
