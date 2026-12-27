# Alibaba.com Product Details API: pricing, parameters and code examples

`alibaba-com/product-detail` · data API · Alibaba.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fproduct-detail#inspect)

**Price:** from $0.001188 per run, depending on parameters · **Modes:** sync

Retrieve comprehensive product specifications, volume tiered pricing, supplier metrics, and SKU variations using an Alibaba.com product ID or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/product-detail", "url": "https://www.alibaba.com/product-detail/_1601725735477.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba-com/product-detail', {'url': 'https://www.alibaba.com/product-detail/_1601725735477.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba-com/product-detail", {
  "url": "https://www.alibaba.com/product-detail/_1601725735477.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba-com/product-detail", sandbase.Params{
	"url": "https://www.alibaba.com/product-detail/_1601725735477.html",
})
```

Same call via the path form: `POST /v1/api/alibaba-com/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row…  |

## Details

This endpoint returns full listing details for an individual Alibaba.com product, including pricing tiers, minimum order quantities, lead times, and SKU variations. It also provides the supplier profile, manufacturing certifications, and fulfillment metrics. Input requires a numeric product identifier or a product detail web link.

### Use cases

- Analyze wholesale quantity tiers and unit costs across global manufacturing suppliers.
- Evaluate supplier reliability using on-time delivery rates, review counts, and factory inspection records.
- Extract product dimensions, weight specifications, and package details to estimate freight logistics.
- Audit available customization levels and production lead times for supply chain planning.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba-com/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.alibaba.com/product-detail/_1601725735477.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | On product actions, the product: its ID, a digit string such as 1601725735477 (the id on product rows), or its Alibaba.com product detail link. On buying_request_detail, the url of a buying_requests row (https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=...) or the token after p=; the numeric id of the row is not accepted. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "alibaba_intl",
  "results": {
    "attributes": [
      {
        "name": "Compatible Brand",
        "value": "For Iphone"
      }
    ],
    "category_id": "380230",
    "category_ids": [
      "44"
    ],
    "category_names": [
      "Consumer Electronics"
    ],
    "certifications": [
      {
        "image_urls": [
          "https://sc04.alicdn.com/kf/H54a0e78aceed48279094450b93b24863U.png"
        ],
        "name": "SVHC",
        "number": "CANEC25029403502",
        "owner_type": "Supplier-owned",
        "type": "INSPECTION_REPORT",
        "valid_period_label": "02/15/2026 - 10/30/2027"
      }
    ],
    "collected_at": "2026-12-27T09:02:00+00:00",
    "company_id": "236131232",
    "currency": "USD",
    "customization_options": [
      "Minor customization"
    ],
    "description": "Shockproof Protection: Provides robust defense against drops and impacts.\n\nMagnetic Ring Compatibility: Securely attaches to magnetic chargers for convenient...",
    "description_image_urls": [
      "https://sc04.alicdn.com/kf/H95bbffec540a4030a94d7fcb8bd3ebe7U.jpg"
    ],
    "description_style": "structured",
    "dispatch_days": 7,
    "faqs": [
      {
        "answer": "a.Over 14 years of experience specializing in mobile phone accessories\nb. Factory Direct Sales, Offering You More Competitive Prices  \nc. Support for Amazon ...",
        "question": "Why buy from Saiboro?"
      }
    ],
    "has_fast_customization": false,
    "has_sample": false,
    "id": "1601725735477",
    "image_urls": [
      "https://sc04.alicdn.com/kf/Hdd66cc41eb35470793aa6199f90b9d57B.jpg"
    ],
    "is_tradable": false,
    "lead_times": [
      {
        "days": 7,
        "max_quantity": 100,
        "min_quantity": 1
      }
    ],
    "listed_at": "2026-03-25T00:00:00+00:00",
    "main_video_id": "6000326660765",
    "min_order_quantity": 10,
    "package_size_label": "20X11X2 cm",
    "package_weight_kg": 0.1,
    "platform": "alibaba_intl",
    "price": 0.69,
    "price_label": "$0.69-0.77",
    "price_max": 0.77,
    "price_min": 0.69,
    "price_tiers": [
      {
        "max_quantity": 499,
        "min_quantity": 10,
        "price": 0.77,
        "price_label": "$0.77"
      }
    ],
    "price_type": "tiered",
    "rating": 4.9,
    "rating_scale": 5,
    "review_count": 24,
    "sales_count": 17856,
    "sales_count_label": "17856 sold",
    "seller_id": "2500000568745",
    "ship_from_country_code": "CN",
    "ship_from_country_codes": [
      "CN"
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | Full title of the product listing. |
| `results.min_order_quantity` | Lowest unit volume required to place an order. |
| `results.price_tiers[]` | Quantity ranges and their corresponding unit price values. |
| `results.lead_times[]` | Expected fulfillment duration in days based on order quantity brackets. |
| `results.skus[]` | Specific SKU variants along with their mapped option values. |
| `results.variant_options[]` | Available variation categories such as color, package type, and model compatibility. |
| `results.certifications[]` | Official inspection reports and regulatory standard certificates tied to the listing. |
| `results.shop_name` | Official business name of the supplier or manufacturer. |
| `results.shop_on_time_delivery_rate` | Percentage of past supplier dispatches executed within the stated timeline. |

### Notes

- The url parameter accepts a raw numeric product ID or a standard Alibaba.com product detail link.
- Direct supplier contact channels are not included in the response.
- Invalid URL structures or unsupported parameter tokens result in an immediate rejection.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba-com/product-detail.json`](../../../catalog/models/alibaba-com/product-detail.json) · Store page: https://www.sandbase.ai/model/alibaba-com/product-detail
