# Crexi Property Details API: pricing, parameters and code examples

`crexi/property-detail` · data API · Crexi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crexi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crexi%2Fproperty-detail#inspect)

**Price:** from $0.002084 per run, depending on parameters · **Modes:** sync

Retrieve comprehensive listing details, pricing, location data, and property attributes for a specific commercial listing on Crexi using its listing URL or ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002084 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084)`

## Call it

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
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("crexi/property-detail", {
  "url": "https://www.crexi.com/properties/2592583"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "crexi/property-detail", sandbase.Params{
	"url": "https://www.crexi.com/properties/2592583",
})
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
