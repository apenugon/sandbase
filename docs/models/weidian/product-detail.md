# Weidian Product Details API: pricing, parameters and code examples

`weidian/product-detail` · data API · Weidian · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/weidian.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=weidian%2Fproduct-detail#inspect)

**Price:** from $0.001 per run, depending on parameters · **Modes:** sync

Retrieve comprehensive product information from Weidian, including inventory, price ranges, variant specifications, and images, using an item ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "weidian/product-detail", "item_id": "2586205997"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('weidian/product-detail', {'item_id': '2586205997'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("weidian/product-detail", {
  "item_id": "2586205997"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "weidian/product-detail", sandbase.Params{
	"item_id": "2586205997",
})
```

Same call via the path form: `POST /v1/api/weidian/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `item_id` | string | yes | Product number, such as 2586205997, or the product's weidian.com link.  |

## Details

This endpoint returns detailed data for a specific Weidian item listing. It delivers titles, full text descriptions, image links, total stock, and variant-level SKU breakdowns. The request requires either a numeric item ID or a direct Weidian product link.

### Use cases

- Monitor stock counts across individual item variants for replenishment alerts.
- Extract product descriptions, titles, and media assets to populate external catalogs.
- Track minimum and maximum listing prices across multiple seller offerings.
- Verify product availability and in-stock status before displaying items to shoppers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/weidian/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_id": "2586205997"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `item_id` | string | Yes | Product number, such as 2586205997, or the product's weidian.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "weidian",
  "results": {
    "collected_at": "2026-12-27T16:47:05+08:00",
    "currency": "CNY",
    "description": "这个是小鹿自己家无纺布工厂--杭州辰阳无纺布有限公司自主生产产品\n\n在抽取式产品中，贝心怡70g的克重单位\n是目前在国内的机器中，所能达到的厚度极zhi了\n所以关于厚度，我这是有话语权的\n \n毫不夸张地说，\n“贝心怡的产品质量，甩棉森好几条街”\n小鹿自己不敢妄言，\n客户这么跟我说，我就敢这么和你们说。\n\n另外，\n...",
    "description_image_urls": [
      "https://si.geilicdn.com/wdseller1291401858-1294000001910782382e0a2396f4_1182_1182.jpg"
    ],
    "image_url": "https://si.geilicdn.com/wdseller1291401858-1a4800000191077ef49f0a23037f_1182_1182.jpg",
    "image_urls": [
      "https://si.geilicdn.com/wdseller1291401858-1a4800000191077ef49f0a23037f_1182_1182.jpg"
    ],
    "in_stock": true,
    "item_id": "2586205997",
    "original_price_max": 1320,
    "original_price_min": 25,
    "platform": "weidian",
    "price_max": 792,
    "price_min": 15,
    "skus": [
      {
        "currency": "CNY",
        "original_price": 25,
        "price": 15,
        "sku_id": "8138864585",
        "stock": 438,
        "title": "单包"
      }
    ],
    "stock": 731,
    "title": "（一提包邮）超厚超厚 芮美佳加厚全棉一次性洗脸巾/洁面巾/美容巾/卸妆 抽取式棉柔巾 秒杀某棉时代",
    "url": "https://weidian.com/item.html?itemID=2586205997"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.item_id` | The unique identifier for the product listing. |
| `results.title` | The title of the product listing. |
| `results.in_stock` | A boolean indicating whether the item has inventory available. |
| `results.stock` | The total available inventory count across all variations. |
| `results.price_min` | The lowest current price among all available variations. |
| `results.price_max` | The highest current price among all available variations. |
| `results.skus[].sku_id` | The unique identifier for a specific product variation. |
| `results.skus[].title` | The name or option description of the specific variation. |
| `results.skus[].stock` | The available inventory count for the specific variation. |
| `results.description_image_urls[]` | Direct URLs to images displayed within the product description. |

### Notes

- The item_id parameter accepts either a numeric ID string or a full weidian.com product URL.
- Product values are reported in Chinese Yuan (CNY).
- Individual variant pricing and inventory appear in the skus list.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/weidian/product-detail.json`](../../../catalog/models/weidian/product-detail.json) · Store page: https://www.sandbase.ai/model/weidian/product-detail
