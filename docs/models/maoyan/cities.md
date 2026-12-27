# Maoyan Cinema Cities API: pricing, parameters and code examples

`maoyan/cities` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fcities#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List all cities with cinema listings on Maoyan ordered by popularity, with an optional result limit.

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
  -d '{"model": "maoyan/cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/cities', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("maoyan/cities", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "maoyan/cities", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/maoyan/cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns every city where Maoyan lists cinemas, ordered with the most popular locations first. Each record provides the city identifier, localized name, pinyin spelling, and rank. You can provide an optional limit to cap the number of returned records.

### Use cases

- Map city names and pinyin representations to Maoyan city identifiers for subsequent cinema lookups.
- Populate city selection menus in regional film and box office dashboards.
- Identify top Chinese theatrical markets sorted by city popularity ranking.
- Standardize geographic location datasets against Maoyan cinema catalog entries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/cities" \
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
  "action": "cities",
  "count": 1173,
  "platform": "maoyan",
  "results": [
    {
      "collected_at": "2026-12-27T04:50:47+00:00",
      "id": "1",
      "name": "北京",
      "pinyin": "beijing",
      "platform": "maoyan",
      "rank": 1
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The name of the executed query action. |
| `count` | The total number of city records included in the results. |
| `platform` | The platform identifier for the source service. |
| `results[]` | The array of city objects ordered by popularity rank. |
| `results[].id` | The unique city identifier required as an input parameter by other city-specific endpoints. |
| `results[].name` | The Chinese name of the city. |
| `results[].pinyin` | The romanized pinyin name of the city. |
| `results[].rank` | The popularity rank of the city, where 1 represents the highest market volume. |
| `results[].collected_at` | The UTC timestamp indicating when the record was captured. |

### Notes

- Omitting the limit parameter returns the entire list of over one thousand cities in one response.
- The endpoint does not use pagination.
- The limit parameter must be an integer of 1 or greater and only caps the maximum records returned.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/cities.json`](../../../catalog/models/maoyan/cities.json) · Store page: https://www.sandbase.ai/model/maoyan/cities
