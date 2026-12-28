# Amazon Germany Variations API: pricing, parameters and code examples

`amazon-de/variations` · data API · Amazon Germany · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amazon-germany.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amazon-de%2Fvariations#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You need the colour/size/style siblings of an ASIN; call product on a sibling for its price and stock.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Fvariations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amazon-de%2Fvariations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-de/variations", "asin": "B07CNDW1TW"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-de/variations', {'asin': 'B07CNDW1TW'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amazon-de/variations", {
  "asin": "B07CNDW1TW"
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
	result, err := c.Run(ctx, "amazon-de/variations", sandbase.Params{
		"asin": "B07CNDW1TW",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amazon-de/variations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.de product URL (/dp/ASIN, /-/en/dp/ASIN, /gp/product/ASIN or /gp/aw/d/ASIN). Supply this or asin.  |
| `asin` | string |  | 10-character Amazon ASIN. Pattern: ^[A-Za-z0-9]{10}$.  |
| `language` | string |  | Storefront copy language (amazon.de `language` parameter). Default German.  |

## Details

This API retrieves the variation dimensions, parent ASIN, and all sibling product variants for an item listed on amazon.de. Requests require either a 10-character Amazon ASIN or a full amazon.de product URL, with an optional language parameter for localized labels.

### Use cases

- Discovering all available size, color, or style variations linked to a specific item.
- Finding the parent ASIN to group related product variations under a single catalog entry.
- Extracting sibling ASINs to inspect their individual price and inventory data.
- Mapping attribute combinations such as dimensions and styles across a product family.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-de/variations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"asin": "B07CNDW1TW"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | 10-character Amazon ASIN. Pattern: ^[A-Za-z0-9]{10}$. |
| `language` | string | No | Storefront copy language (amazon.de `language` parameter). Default German. |
| `url` | string | No | HTTPS amazon.de product URL (/dp/ASIN, /-/en/dp/ASIN, /gp/product/ASIN or /gp/aw/d/ASIN). Supply this or asin. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B07CNDW1TW",
  "count": 7,
  "dimensions": [
    {
      "key": "size_name",
      "label": "Größe",
      "values": [
        "40"
      ]
    }
  ],
  "marketplace": "amazon.de",
  "observed_at_ms": 1798333107733,
  "parent_asin": "B0H25PL212",
  "url": "https://www.amazon.de/dp/B07CNDW1TW",
  "variants": [
    {
      "asin": "B07CNDVV31",
      "attributes": {
        "size_name": "180",
        "style_name": "180"
      },
      "selected": false,
      "url": "https://www.amazon.de/dp/B07CNDVV31"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `parent_asin` | The 10-character Amazon identifier for the parent listing that groups all variants. |
| `count` | Total number of variant ASINs discovered for the product. |
| `dimensions[].key` | Internal attribute key identifying the variation axis, such as size_name or style_name. |
| `dimensions[].label` | Display label for the variation axis in the requested storefront language. |
| `dimensions[].values[]` | List of distinct option values available along this variation dimension. |
| `variants[].asin` | The 10-character ASIN corresponding to the specific variant item. |
| `variants[].attributes` | Key-value map assigning a specific value for each variation dimension to this variant. |
| `variants[].selected` | Boolean flag indicating if this variant matches the ASIN or URL supplied in the request. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the listing data was checked. |

### Notes

- Provide either a 10-character `asin` matching `^[A-Za-z0-9]{10}$` or a supported amazon.de product `url`.
- The `language` parameter defaults to German (`de_DE`) and controls the language of localized strings such as `dimensions[].label`.
- Variation responses do not include pricing or stock; pass a sibling ASIN to [amazon-de/product](/apis/amazon-de/product) or [amazon-de/offers](/apis/amazon-de/offers) to fetch detailed offer data.
- Data comes from Amazon Germany and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-de/variations.json`](../../../catalog/models/amazon-de/variations.json) · Store page: https://www.sandbase.ai/model/amazon-de/variations
