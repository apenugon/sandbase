# Crexi Property Details API: pricing, parameters and code examples

`crexi/property-detail` · data API · Crexi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crexi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crexi%2Fproperty-detail#inspect)

**Price:** $0.002084 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive listing details, pricing, location data, and property attributes for a specific commercial listing on Crexi using its listing URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crexi%2Fproperty-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crexi%2Fproperty-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crexi/property-detail", "url": "https://www.crexi.com/properties/2592583"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crexi/property-detail', {'url': 'https://www.crexi.com/properties/2592583'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crexi/property-detail", {
  "url": "https://www.crexi.com/properties/2592583"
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
	result, err := c.Run(ctx, "crexi/property-detail", sandbase.Params{
		"url": "https://www.crexi.com/properties/2592583",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crexi/property-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Identifies the target property using either a full Crexi URL containing a numeric listing ID (such as /properties/<ID>) or the raw numeric ID string extracted from a search result id field. URLs with text-only slugs…  |

## Details

This endpoint extracts detailed information for a commercial real estate listing on Crexi. It requires a property URL with a numeric ID or the numeric ID itself. The returned data includes property status, geographic coordinates, full address, key highlights, and descriptive text.

### Use cases

- Evaluate commercial properties by inspecting asking price, subtypes, and location coordinates.
- Enrich internal real estate databases with Crexi listing descriptions and property highlights.
- Track listing status and modification timestamps for targeted retail or commercial spaces.
- Map commercial properties accurately using the returned latitude and longitude coordinates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crexi/property-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.crexi.com/properties/2592583"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Identifies the target property using either a full Crexi URL containing a numeric listing ID (such as /properties/<ID>) or the raw numeric ID string extracted from a search result id field. URLs with text-only slugs cannot be resolved, and /lease/<ID> links cannot be used for details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "property_detail",
  "platform": "crexi",
  "results": {
    "address": "8926 Jensen Dr",
    "city": "Houston",
    "county": "Harris County",
    "highlights": [
      "1,176 SF 2nd gen restaurant with a drive-thru and pylon sign"
    ],
    "id": 2592583,
    "lat": 29.8422425,
    "listed_at": "2026-09-21T18:35:17.241000+00:00",
    "lng": -95.3425305,
    "name": "2nd GEN Restaurant W/ Drive-thru",
    "platform": "crexi",
    "postal_code": "77093",
    "price": 100000,
    "property_subtypes": [
      "QSR/Fast Food"
    ],
    "property_types": [
      "Retail"
    ],
    "state": "TX",
    "status": "Active",
    "text": "<p><strong>For registration requirements and regulations, please review </strong><strong style=\"\"><a href=\"https://learn.crexi.com/how-to-register-for-an-auc...",
    "updated_at": "2026-12-16T15:37:24.999000+00:00",
    "url": "https://www.crexi.com/properties/2592583"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier for the Crexi listing. |
| `results.name` | Headline title of the property listing. |
| `results.price` | Listed asking price for the commercial property. |
| `results.status` | Current listing state, such as Active. |
| `results.address` | Street address where the property is located. |
| `results.highlights[]` | Key feature summary bullet points for the listing. |
| `results.property_types[]` | High-level real estate classifications, such as Retail. |
| `results.lat` | Latitude coordinate of the property location. |
| `results.lng` | Longitude coordinate of the property location. |
| `results.text` | HTML-formatted full listing description and property notes. |

### Notes

- Accepts either a full Crexi URL containing a numeric ID or the raw numeric listing ID string.
- URLs with text-only slugs or lease listing links cannot be resolved.
- Timestamp fields follow standard ISO 8601 formatting with UTC offsets.

### Pricing

$0.002084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crexi/property-detail.json`](../../../catalog/models/crexi/property-detail.json) · Store page: https://www.sandbase.ai/model/crexi/property-detail
