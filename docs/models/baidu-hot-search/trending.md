# Baidu Hot Search Trending Searches API: pricing, parameters and code examples

`baidu-hot-search/trending` · data API · Baidu Hot Search · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/baidu-hot-search.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=baidu-hot-search%2Ftrending#inspect)

**Price:** from $0.015895 per run, depending on parameters · **Modes:** sync

Get real-time search rankings, heat scores, brief summaries, and URLs from Baidu trending boards based on the selected category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.015895 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.015895)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "baidu-hot-search/trending"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('baidu-hot-search/trending', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("baidu-hot-search/trending", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "baidu-hot-search/trending", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/baidu-hot-search/trending` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board` | string |  | Which board: realtime (default, trending searches), finance, livelihood (daily life), novel, movie or teleplay (TV series).  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns ranked search queries and media entries from Baidu Hot Search boards. You can select specific boards such as realtime, finance, livelihood, novel, movie, or teleplay. An optional limit parameter restricts the total number of entries in the response.

### Use cases

- Track breaking news and viral topics across mainland China in real time.
- Monitor audience interest across entertainment categories like movies and television series.
- Aggregate financial discussion topics and market-related search queries.
- Display popular search keywords and engagement scores on monitoring dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/baidu-hot-search/trending" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | Which board: realtime (default, trending searches), finance, livelihood (daily life), novel, movie or teleplay (TV series). |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "trending",
  "count": 51,
  "platform": "baidu_hot",
  "results": [
    {
      "board": "realtime",
      "collected_at": "2026-12-27T16:37:40+08:00",
      "is_pinned": true,
      "keyword": "促进中外人民友好事业谱新篇",
      "platform": "baidu_hot",
      "rank": 1,
      "url": "https://m.baidu.com/s?word=%E4%BF%83%E8%BF%9B%E4%B8%AD%E5%A4%96%E4%BA%BA%E6%B0%91%E5%8F%8B%E5%A5%BD%E4%BA%8B%E4%B8%9A%E8%B0%B1%E6%96%B0%E7%AF%87&sa=fyb_news"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of search topics returned in the response. |
| `results[].rank` | Position of the topic on the specified trending board. |
| `results[].keyword` | Search query or topic phrase. |
| `results[].hot_score` | Popularity metric measuring search volume and user engagement. |
| `results[].rank_change` | Direction or status of rank movement compared to prior intervals. |
| `results[].is_pinned` | Indicates whether the entry is fixed to the top position on the board. |
| `results[].description` | Short contextual summary explaining why the topic is trending. |
| `results[].url` | Web address directing to the Baidu search results page for the keyword. |

### Notes

- The board parameter accepts realtime, finance, livelihood, novel, movie, or teleplay, defaulting to realtime when omitted.
- The limit parameter accepts an integer of 1 or higher to restrict the returned list size without altering source contents.
- Pinned entries at the top of the board often lack values for hot_score, rank_change, description, and image_url.

### Pricing

$0.015895 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/baidu-hot-search/trending.json`](../../../catalog/models/baidu-hot-search/trending.json) · Store page: https://www.sandbase.ai/model/baidu-hot-search/trending
