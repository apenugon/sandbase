# Tokopedia Product Details API: pricing, parameters and code examples

`tokopedia/product-detail` · data API · Tokopedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tokopedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tokopedia%2Fproduct-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up full product data from a Tokopedia product URL, including pricing, description text, stock, review metrics, and shop information.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tokopedia%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tokopedia/product-detail", "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-cerdas-kontrol-sentuh-untuk-iphone-dan-android-1731477216369411872"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tokopedia/product-detail', {'url': 'https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-cerdas-kontrol-sentuh-untuk-iphone-dan-android-1731477216369411872'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("tokopedia/product-detail", {
  "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-cerdas-kontrol-sentuh-untuk-iphone-dan-android-1731477216369411872"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "tokopedia/product-detail", sandbase.Params{
		"url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-cerdas-kontrol-sentuh-untuk-iphone-dan-android-1731477216369411872",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/tokopedia/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Tokopedia product link, the url on search and store rows. Other forms are rejected before any charge.  |

## Details

Retrieve detailed information for any Tokopedia product listing using its item link. The response includes titles, media assets, full specifications, inventory levels, ratings, and seller attributes.

### Use cases

- Track inventory quantities and current promotional prices for competitor merchandise.
- Extract complete product descriptions and specification tables to audit listing quality.
- Monitor buyer ratings, review volumes, and historical sales performance over time.
- Verify store badges and merchant tiers associated with specific marketplace listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tokopedia/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-cerdas-kontrol-sentuh-untuk-iphone-dan-android-1731477216369411872"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Tokopedia product link, the url on search and store rows. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "product_detail",
  "platform": "tokopedia",
  "results": {
    "category_id": "565",
    "category_ids": [
      "578"
    ],
    "category_name": "Earphone",
    "category_names": [
      "Audio, Kamera & Elektronik Lainnya"
    ],
    "collected_at": "2026-12-27T08:45:41+00:00",
    "condition_label": "NEW",
    "currency": "IDR",
    "discount_percent": 74,
    "id": "100520424370",
    "image_url": "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/57eb485662474a34b7b05f1028fb16f3~tplv-aphluv4xwc-resize-jpeg:700:0.jpeg?lk3s=0ccea5...",
    "image_urls": [
      "https://p16-images-sign-sg.tokopedia-static.net/tos-alisg-i-aphluv4xwc-sg/57eb485662474a34b7b05f1028fb16f3~tplv-aphluv4xwc-resize-jpeg:700:0.jpeg?lk3s=0ccea5..."
    ],
    "is_cod": true,
    "is_in_stock": true,
    "is_official": false,
    "is_power_merchant": true,
    "is_preorder": false,
    "listed_at": "2025-05-21T13:06:32+00:00",
    "max_order": 4062,
    "min_order": 1,
    "original_price": 139000,
    "platform": "tokopedia",
    "price": 36800,
    "product_key": "ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-cerdas-kontrol-sentuh-untuk-iphone-dan-andro...",
    "rating_score": 4.7,
    "review_count": 101104,
    "sales_count": 738984,
    "sales_count_label": "738,9 rb",
    "shop_domain": "ky-fast-indonesia",
    "shop_id": "7496156860489960224",
    "shop_name": "KY FAST INDONESIA",
    "shop_url": "https://www.tokopedia.com/ky-fast-indonesia",
    "specs": [
      {
        "name": "Kondisi",
        "value": "Baru"
      }
    ],
    "stock_count": 4062,
    "text": "DAFTAR PRODUKAnda akan mendapatkan barang-barang berikut:\n\nX55 Earphone Tidur x 1.\nManual x 1.\nKabel USB-C x 1.\nParameter Produk Earphone Tidur X55\n2 Gratis:...",
    "title": "KY X55 Earphone Tidur Suara Stereo Level HiFi, Tahan Air iPX5, Mikrofon Internal, ENC Noise Reduction Layar Digital Cerdas Kontrol Sentuh untuk iPhone dan An...",
    "url": "https://www.tokopedia.com/ky-fast-indonesia/ky-x55-earphone-tidur-suara-stereo-level-hifi-tahan-air-ipx5-mikrofon-internal-enc-noise-reduction-layar-digital-...",
    "variant_labels": [
      "warna: Dril"
    ],
    "weight_kg": 0.044
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique product identifier assigned by Tokopedia. |
| `results.title` | Full display name of the item listing. |
| `results.price` | Current selling price in the store currency. |
| `results.original_price` | List price prior to discounts. |
| `results.stock_count` | Number of units currently available in stock. |
| `results.rating_score` | Average customer review rating on a five-point scale. |
| `results.image_urls[]` | Direct URLs for all product listing images. |
| `results.specs[].name` | Attribute name listed in the product specifications table. |
| `results.shop_name` | Display name of the store offering the product. |

### Notes

- The url parameter requires a full Tokopedia product page URL as found in search or category results.
- Links with unexpected formats are rejected prior to execution.
- Specs and variant arrays reflect the specific configuration options exposed by the seller.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tokopedia/product-detail.json`](../../../catalog/models/tokopedia/product-detail.json) · Store page: https://www.sandbase.ai/model/tokopedia/product-detail
