# Dianping Must-Stay List Cities API: pricing, parameters and code examples

`dianping/must-stay-cities` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fmust-stay-cities#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List all cities featured on Dianping's Must-Stay hotel list along with city identifiers, hotel counts, and platform rankings.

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
  -d '{"model": "dianping/must-stay-cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/must-stay-cities', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("dianping/must-stay-cities", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "dianping/must-stay-cities", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/dianping/must-stay-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns the 33 cities included in Dianping's 2021 Must-Stay List for hotels. Each entry provides the city name, identifier, pinyin transliteration, and total count of featured hotels. An optional limit parameter can be provided to restrict the number of results.

### Use cases

- Retrieve city identifiers required to query specific Dianping Must-Stay hotel rankings.
- Compare total featured hotel counts across participating cities on Dianping.
- Filter cities by domestic or overseas classification for regional travel research.
- Map Chinese city names to their standardized pinyin transliterations and platform IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/must-stay-cities" \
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
  "action": "must_stay_cities",
  "count": 33,
  "platform": "dianping",
  "results": [
    {
      "collected_at": "2026-12-27T08:38:44+00:00",
      "id": "2",
      "is_hot": false,
      "is_new": false,
      "is_overseas": false,
      "name": "北京",
      "pinyin": "beijing",
      "platform": "dianping",
      "rank": 1,
      "shop_count": 47,
      "year": 2021
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of city records returned in the response. |
| `results[].id` | Unique Dianping identifier for the city used in city-specific list queries. |
| `results[].name` | Name of the city in Simplified Chinese. |
| `results[].pinyin` | Romanized pinyin transcription of the city name. |
| `results[].is_overseas` | Indicates whether Dianping classifies the location as overseas, including Hong Kong, Macau, and Taiwan. |
| `results[].rank` | Platform sort order of the city, ordered alphabetically by pinyin. |
| `results[].shop_count` | Number of hotels from this city selected for the list. |
| `results[].year` | Year of the Must-Stay List edition. |

### Notes

- Returns all 33 cities in a single response with no pagination required.
- Set the optional limit parameter to cap the number of returned entries.
- The dataset reflects the 2021 edition of the Must-Stay List.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/must-stay-cities.json`](../../../catalog/models/dianping/must-stay-cities.json) · Store page: https://www.sandbase.ai/model/dianping/must-stay-cities
