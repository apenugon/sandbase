# Alibaba.com Search Suggestions API: pricing, parameters and code examples

`alibaba-com/search-suggest` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fsearch-suggest#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

Get autocomplete suggestions and trending search keywords from Alibaba.com using an optional text prefix.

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
  -d '{"model": "alibaba-com/search-suggest"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/search-suggest', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba-com/search-suggest", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba-com/search-suggest", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/alibaba-com/search-suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string |  | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search…  |

## Details

This endpoint returns real-time keyword suggestions from the search box or platform-wide trending searches when no keyword is provided. Each entry includes the suggested query and its display rank. The query accepts an optional English prefix and an optional result limit.

### Use cases

- Powering autocomplete features in retail and wholesale product search bars.
- Tracking trending product searches across wholesale categories.
- Analyzing popular query phrasing for product catalog optimization.
- Discovering high-volume related search phrases for market research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/search-suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Search words in English: a product word on search, a product word or company name on supplier_search, the first letters typed into the search box on search_suggest (leave it out for trending searches), a word to search one store on shop_products, and an optional filter on buying_requests. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search_suggest",
  "count": 18,
  "platform": "alibaba_intl",
  "results": [
    {
      "collected_at": "2026-12-27T09:02:21+00:00",
      "keyword": "watch",
      "platform": "alibaba_intl",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | Name of the executed search operation. |
| `count` | Total count of suggestion items returned in the response. |
| `platform` | Platform identifier associated with the search data. |
| `results[]` | List of search suggestions or trending terms. |
| `results[].collected_at` | Timestamp in UTC showing when the suggestion data was captured. |
| `results[].keyword` | Suggested or trending search term. |
| `results[].platform` | Platform identifier for the individual keyword entry. |
| `results[].rank` | Numerical position of the keyword in the suggestion list. |

### Notes

- Leaving out the keyword parameter returns up to 18 trending searches.
- Entering a prefix in the keyword parameter returns search autocomplete suggestions, typically up to 10 items.
- This endpoint does not support pagination.
- The limit parameter only truncates the final list and does not retrieve additional records.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/search-suggest.json`](../../../catalog/models/alibaba-com/search-suggest.json) · Store page: https://www.sandbase.ai/model/alibaba-com/search-suggest
