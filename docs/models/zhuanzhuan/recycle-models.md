# Zhuanzhuan Trade-In Model Lookup API: pricing, parameters and code examples

`zhuanzhuan/recycle-models` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-models#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

Search Zhuanzhuan's trade-in device catalog by keyword to retrieve matching device models, identifiers, and maximum trade-in quotes.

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
  -d '{"model": "zhuanzhuan/recycle-models", "keyword": "iPhone 15"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/recycle-models', {'keyword': 'iPhone 15'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("zhuanzhuan/recycle-models", {
  "keyword": "iPhone 15"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "zhuanzhuan/recycle-models", sandbase.Params{
	"keyword": "iPhone 15",
})
```

Same call via the path form: `POST /v1/api/zhuanzhuan/recycle-models` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `keyword` | string | yes | Search words: for search, item words such as iPhone 15 Pro, MacBook or Switch; for recycle_models, model words such as iPhone 15 or Mate 60. Up to 80 characters.  |

## Details

This endpoint retrieves device records from Zhuanzhuan's trade-in catalog matching a query string. Each record contains model names, identifiers, category classifications, and upper trade-in quote estimates. You supply a search keyword and an optional limit to cap the number of returned entries.

### Use cases

- Retrieve Zhuanzhuan model identifiers to query secondary market pricing endpoints.
- Track maximum trade-in valuation benchmarks across smartphone and electronics models.
- Map internal device inventories to Zhuanzhuan catalog IDs.
- Build autocompletion menus for device trade-in quote tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/recycle-models" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "iPhone 15"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search words: for search, item words such as iPhone 15 Pro, MacBook or Switch; for recycle_models, model words such as iPhone 15 or Mate 60. Up to 80 characters. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recycle_models",
  "count": 26,
  "platform": "zhuanzhuan",
  "results": [
    {
      "brand_id": "10530",
      "brand_name": "苹果",
      "category_id": "101",
      "category_name": "手机",
      "collected_at": "2026-12-27T08:47:50+00:00",
      "currency": "CNY",
      "image_url": "https://pic1.zhuanstatic.com/zhuanzh/2abcaf67-b28e-4b5f-be40-223068cd96f3.png",
      "max_recycle_price": 2510,
      "model": "iPhone 15",
      "model_id": "129387",
      "platform": "zhuanzhuan",
      "price_label": "最高回收价",
      "rank": 1,
      "series_id": "1851"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of matching trade-in models returned in the response. |
| `results[].model_id` | The unique identifier assigned to the trade-in device model. |
| `results[].model` | The standard commercial name of the device model. |
| `results[].brand_name` | The brand or manufacturer name of the device. |
| `results[].category_name` | The product category classification for the device. |
| `results[].max_recycle_price` | The highest available trade-in quote in CNY. |
| `results[].series_id` | The identifier representing the product series. |
| `results[].image_url` | The image URL for the catalog device model. |

### Notes

- The keyword parameter accepts query strings up to 80 characters.
- Results return in a single response without pagination support.
- The optional limit parameter restricts the count of returned results but does not fetch additional records beyond the initial match set.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/recycle-models.json`](../../../catalog/models/zhuanzhuan/recycle-models.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/recycle-models
