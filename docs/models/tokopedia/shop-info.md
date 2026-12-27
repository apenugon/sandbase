# Tokopedia Store Profile API: pricing, parameters and code examples

`tokopedia/shop-info` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fshop-info#inspect)

**Price:** from $0.002146 per run, depending on parameters · **Modes:** sync

Retrieve profile details, follower counts, verification badges, and listing counts for a Tokopedia merchant using a store domain, URL, or shop number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002146 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002146)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/shop-info", "shop": "ky-fast-indonesia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/shop-info', {'shop': 'ky-fast-indonesia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tokopedia/shop-info", {
  "shop": "ky-fast-indonesia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tokopedia/shop-info", sandbase.Params{
	"shop": "ky-fast-indonesia",
})
```

Same call via the path form: `POST /v1/api/tokopedia/shop-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number.  |

## Details

This endpoint returns public store metadata for a single Tokopedia merchant, including location, join date, follower counts, and branding image links. Input queries accept a store domain slug, a full store URL, or a numeric store identifier. Certain transaction and showcase metrics appear only for merchants that display them publicly.

### Use cases

- Track seller catalog size and follower growth over time.
- Verify whether a merchant holds Official Store or Gold Merchant status.
- Extract store registration dates and locations for merchant verification.
- Collect current store logos and banner image links for catalog displays.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/shop-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "ky-fast-indonesia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | A store domain such as ky-fast-indonesia (the shop_domain on rows), a store link, or the store number. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_info",
  "platform": "tokopedia",
  "results": {
    "banner_url": "https://images.tokopedia.net/img/cache/1334/BpoSLE/seller_no_cover_0.png",
    "collected_at": "2026-12-27T08:45:42+00:00",
    "follower_count": 368,
    "is_gold": false,
    "is_official": false,
    "joined_at": "2025-04-18T17:00:00+00:00",
    "location": "Kab. Tangerang",
    "logo_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/0a354aa9c637437aaa10644c8532ff02~tplv-aphluv4xwc-white-pad-v1:215:215.jpeg?lk3s=0bb...",
    "open_since_label": "April 2025",
    "platform": "tokopedia",
    "product_count": 47,
    "shop_domain": "ky-fast-indonesia",
    "shop_id": "7496156860489960224",
    "shop_name": "KY FAST INDONESIA",
    "shop_url": "https://www.tokopedia.com/ky-fast-indonesia",
    "showcase_count": 4,
    "status_code": "1"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.shop_name` | Display name of the store. |
| `results.shop_domain` | Store domain slug used in the store URL path. |
| `results.shop_id` | Unique numeric identifier for the store. |
| `results.follower_count` | Total count of platform users following the store. |
| `results.product_count` | Total count of active product listings from the store. |
| `results.is_official` | True if the merchant holds official store verification. |
| `results.is_gold` | True if the merchant holds Gold Merchant status. |
| `results.location` | City or regency where the merchant operates. |
| `results.joined_at` | Timestamp indicating when the merchant registered on the platform. |
| `results.showcase_count` | Number of product showcases configured by the store. |

### Notes

- The shop parameter accepts a store domain slug, a full Tokopedia store URL, or a numeric shop ID.
- Fields such as sales_count, total_tx_success, and showcase_count appear only when made public by the platform for that store.
- Each request resolves and returns data for one store.

### Pricing

$0.002146 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/shop-info.json`](../../../catalog/models/tokopedia/shop-info.json) · Store page: https://www.sandbase.ai/model/tokopedia/shop-info
