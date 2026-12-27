# Pinduoduo Flash Sale Products API: pricing, parameters and code examples

`pinduoduo/flash-sales` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fflash-sales#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

List active limited-time flash sale products from Pinduoduo with an optional result count limit.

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
  -d '{"model": "pinduoduo/flash-sales"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/flash-sales', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("pinduoduo/flash-sales", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "pinduoduo/flash-sales", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/pinduoduo/flash-sales` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint retrieves active limited-time flash sale items featured on Pinduoduo. Each entry provides product titles, original and promotional prices in Chinese Yuan (CNY), sale start and end timestamps, and inventory levels. An optional limit parameter caps the number of items returned.

### Use cases

- Track competitor discount rates and flash sale pricing strategies in real time.
- Monitor inventory depletion rates during limited-time promotions.
- Aggregate discounted product deals for external shopping recommendation feeds.
- Analyze schedule patterns and timing windows of featured promotional campaigns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/flash-sales" \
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
  "action": "flash_sales",
  "count": 20,
  "platform": "pinduoduo",
  "results": [
    {
      "category_ids": [
        "6398"
      ],
      "collected_at": "2026-12-27T08:42:42+00:00",
      "currency": "CNY",
      "ends_at": "2026-12-27T15:59:00+00:00",
      "group_price": 29,
      "id": "922391355296",
      "image_urls": [
        "https://img.pddpic.com/mms-goods-image/2026-09-13/71593a25-6d6c-4fff-8c44-9cfb06963613.png.a.jpeg"
      ],
      "original_price": 55,
      "platform": "pinduoduo",
      "price": 10.75,
      "rank": 1,
      "sales_count": 16772,
      "sales_count_label": "已抢12.8万+斤",
      "single_buy_price": 30,
      "starts_at": "2026-12-25T16:00:00+00:00",
      "stock_count": 33204,
      "title": "2斤26年白沙花生米农家自产新鲜花生仁无壳精选圆粒花生米",
      "total_stock_count": 49976,
      "url": "https://mobile.yangkeduo.com/goods.html?goods_id=922391355296"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the flash sale item. |
| `results[].title` | The full product title. |
| `results[].price` | The active promotional sale price in Chinese Yuan (CNY). |
| `results[].group_price` | The standard group-order price prior to the flash discount. |
| `results[].original_price` | The benchmark or list price before any discounts. |
| `results[].sales_count` | The number of units sold during the current promotion window. |
| `results[].stock_count` | The remaining stock available for the item. |
| `results[].starts_at` | The ISO 8601 timestamp marking when the flash promotion begins. |
| `results[].ends_at` | The ISO 8601 timestamp marking when the flash promotion concludes. |

### Notes

- The endpoint does not support pagination and returns approximately 15 to 20 products per call.
- Setting the optional limit parameter restricts the output list size but does not fetch extra items.
- All monetary amounts are denominated in Chinese Yuan (CNY).

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/flash-sales.json`](../../../catalog/models/pinduoduo/flash-sales.json) · Store page: https://www.sandbase.ai/model/pinduoduo/flash-sales
