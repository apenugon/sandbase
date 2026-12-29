# IKEA Variants API: pricing, parameters and code examples

`ikea/variants` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ikea.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ikea%2Fvariants#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Read source-linked color/style alternatives of an IKEA product in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ikea%2Fvariants#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ikea%2Fvariants#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/variants", "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ikea/variants', {'url': 'https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ikea/variants", {
  "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"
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
	result, err := c.Run(ctx, "ikea/variants", sandbase.Params{
		"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ikea/variants` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical IKEA product URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to…  |

## Details

This API retrieves source-linked style, finish, and color alternatives for an IKEA product across regional storefronts. It accepts a single canonical IKEA product URL matching supported country and language paths. The response provides URLs and labels for each variant within the same market.

### Use cases

- Discovering all available color and finish options for a specific IKEA product listing.
- Extracting variant URLs to check stock and pricing via downstream requests.
- Mapping parent-child product relationships to organize catalog hierarchies.
- Automating catalog indexing across multiple finishes of the same furniture line.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ikea/variants" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical IKEA product URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to www.ikea.com. No query or fragment. Pattern: ^(?:https://www\.ikea\.com/(?:ae/(?:ar/en)/at/(?:de/en)/au/en/be/(?:en/fr/nl)/bh/(?:ar/en)/ca/(?:en/fr)/ch/(?:de/en/fr/it)/cl/es/co/es/cz/(?:cs/en)/de/(?:de/en)/dk/da/ee/(?:en/et/ru)/eg/(?:ar/en)/es/(?:ca/en/es/eu/gl)/fi/(?:en/fi/sv)/fr/fr/gb/en/hr/hr/hu/hu/ie/en/il/he/in/en/it/it/jo/(?:ar/en)/jp/(?:en/ja)/kr/(?:en/ko)/kw/(?:ar/en)/lt/(?:en/lt/ru)/lv/(?:en/lv/ru)/ma/(?:ar/en/fr)/mx/(?:en/es)/my/(?:en/ms)/nl/(?:en/nl)/no/(?:en/no)/nz/en/om/(?:ar/en)/ph/en/pl/pl/pt/(?:en/pt)/qa/(?:ar/en)/ro/ro/rs/sr/sa/(?:ar/en)/se/(?:en/sv)/sg/en/si/sl/sk/sk/th/(?:en/th)/us/(?:en/es))//https://(?:www\.)?ikea\.(?:ae/at/be/bh/ca/ch/cl/co\.il/co\.jp/co\.nz/co\.th/co\.uk/com\.au/com\.co/com\.eg/com\.mx/com\.my/com\.sg/cz/de/dk/ee/eg/fi/fr/hr/hu/ie/in/it/jo/jp/kr/lt/lv/ma/mx/nl/no/om/ph/pl/pt/qa/ro/rs/sa/se/sg/si/sk/us)/(?:[a-z]{2}/){0,2})p/[a-z0-9]+(?:-[a-z0-9]+)*-s?[0-9]{8}/$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "continuation": null,
  "currency": "USD",
  "delivery_availability": null,
  "language": "en",
  "market": "US",
  "observed_at_ms": 1797167831715,
  "records": [
    {
      "label": "Black oak effect",
      "url": "https://www.ikea.com/us/en/p/billy-bookcase-black-oak-effect-40477340/"
    }
  ],
  "source_url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
  "store_stock": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `source_url` | The canonical IKEA product URL supplied in the request. |
| `market` | The two-letter country or market code parsed from the product URL storefront. |
| `language` | The two-letter ISO language code associated with the localized storefront. |
| `currency` | The three-letter ISO currency code used in the localized market. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the product variant data was captured. |
| `complete` | Boolean flag indicating whether all linked variants were retrieved. |
| `records[]` | List of linked product alternatives available for the item. |
| `records[].label` | The descriptive text identifying the variation, such as color, finish, or material. |
| `records[].url` | The canonical product page URL for the specific variant in the same market. |

### Notes

- The input `url` must follow the canonical product URL pattern ending in an 8-digit product ID, without query parameters or URL fragments.
- All discovered variant URLs remain within the same market and language directory as the input product.
- Data comes from IKEA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/variants.json`](../../../catalog/models/ikea/variants.json) · Store page: https://www.sandbase.ai/model/ikea/variants
