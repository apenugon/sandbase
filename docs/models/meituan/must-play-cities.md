# Meituan Must-Play List Cities API: pricing, parameters and code examples

`meituan/must-play-cities` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fmust-play-cities#inspect)

**Price:** from $0.0045 per run, depending on parameters · **Modes:** sync

List domestic and international cities featured on Meituan's annual Must-Play List of attractions, venues, and destinations. The endpoint accepts an optional limit parameter to restrict the number of returned records.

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
  -d '{"model": "meituan/must-play-cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/must-play-cities', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meituan/must-play-cities", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meituan/must-play-cities", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/meituan/must-play-cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns every city included in the current year's Must-Play List across China and overseas destinations. It provides Meituan city IDs, pinyin transliterations, venue counts, and status indicators in a single response without pagination. An optional limit parameter can be specified to truncate the output list.

### Use cases

- Retrieve valid Meituan city IDs required to query specific Must-Play attraction rankings.
- Identify trending and newly added travel destination cities across domestic and overseas regions.
- Track the total count of featured entertainment and tourism venues per city.
- Build destination directories sorted by alphabetical pinyin rank.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/must-play-cities" \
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
  "action": "must_play_cities",
  "count": 230,
  "platform": "meituan",
  "results": [
    {
      "collected_at": "2026-12-27T08:41:50+00:00",
      "id": "150",
      "is_hot": false,
      "is_new": false,
      "is_overseas": false,
      "name": "阿拉善",
      "pinyin": "alashan",
      "platform": "meituan",
      "rank": 1,
      "shop_count": 4,
      "year": 2026
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of cities returned in the response. |
| `results[].id` | Meituan city identifier used to query city-specific Must-Play venue lists. |
| `results[].name` | Name of the city in Chinese characters. |
| `results[].pinyin` | Romanized pinyin transcription of the city name. |
| `results[].is_overseas` | Boolean flag indicating whether the destination is outside mainland China, including Hong Kong, Macau, and Taiwan. |
| `results[].shop_count` | Number of attractions and venues selected for the current year's list in this city. |
| `results[].is_hot` | Boolean flag indicating whether the city is designated as a popular destination. |
| `results[].is_new` | Boolean flag indicating whether the city is a new addition to the list for the current year. |
| `results[].rank` | Alphabetical sorting order index based on the city's pinyin name. |
| `results[].year` | Release year of the active Must-Play List. |

### Notes

- A single call returns the complete dataset of approximately 230 cities without pagination.
- City IDs returned by this endpoint are specific to Meituan and differ from Dianping IDs.
- The limit parameter only truncates the returned array and does not provide offset or page controls.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/must-play-cities.json`](../../../catalog/models/meituan/must-play-cities.json) · Store page: https://www.sandbase.ai/model/meituan/must-play-cities
