# Overture Maps Place API: pricing, parameters and code examples

`overture-maps/place` · data API · Overture Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/overture-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=overture-maps%2Fplace#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Refresh or resolve a known Overture place id; check whether a place still exists in the latest release.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "overture-maps/place", "id": "eb919c25-e837-4af4-9d70-e042804f03b3"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('overture-maps/place', {'id': 'eb919c25-e837-4af4-9d70-e042804f03b3'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("overture-maps/place", {
  "id": "eb919c25-e837-4af4-9d70-e042804f03b3"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "overture-maps/place", sandbase.Params{
	"id": "eb919c25-e837-4af4-9d70-e042804f03b3",
})
```

Same call via the path form: `POST /v1/api/overture-maps/place` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | GERS id (UUID), such as 0a86da02-322e-432b-9e6a-9943a21eccff.  |

## Details

The Overture Maps Place API retrieves complete details for a single place record from the latest Overture Maps release using its unique identifier. It requires a Global Entity Reference System (GERS) UUID as input. The response includes location coordinates, contact details, addresses, brand metadata, and source provenance.

### Use cases

- Look up full details for places previously discovered using search endpoints like [overture-maps/places-nearby](/apis/overture-maps/places-nearby).
- Verify if an existing place record still exists in the most recent Overture Maps release.
- Retrieve the geographic coordinates, address, and phone numbers for a specific GERS place ID.
- Inspect data provenance, update timestamps, and underlying licensing for an individual place entity.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/overture-maps/place" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "eb919c25-e837-4af4-9d70-e042804f03b3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | GERS id (UUID), such as 0a86da02-322e-432b-9e6a-9943a21eccff. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "© OpenStreetMap contributors, © Overture Maps Foundation. Places data is CDLA-Permissive-2.0, Foursquare-sourced records Apache-2.0; each record lists its so...",
  "observed_at_ms": 1798334028495,
  "place": {
    "addresses": [
      {
        "country": "US",
        "freeform": "350 5th Ave",
        "locality": "New York",
        "postcode": "10118-0001",
        "region": "US-NY"
      }
    ],
    "basic_category": null,
    "brand": {
      "name": "Shop To Home",
      "wikidata": null
    },
    "category": null,
    "category_hierarchy": [],
    "confidence": 0.2772506773471832,
    "emails": [],
    "id": "eb919c25-e837-4af4-9d70-e042804f03b3",
    "latitude": 40.748399,
    "longitude": -73.985699,
    "name": "Shop To Home",
    "operating_status": null,
    "phones": [
      "+12127363100"
    ],
    "socials": [
      "https://www.facebook.com/1302646262939055"
    ],
    "sources": [
      {
        "dataset": "meta",
        "license": "CDLA-Permissive-2.0",
        "property": null,
        "record_id": "1302646262939055",
        "update_time": "2026-11-02T00:00:00.000Z"
      }
    ],
    "version": 1,
    "websites": []
  },
  "release": "2026-12-16.0"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `place.id` | The unique GERS identifier for the place formatted as a UUID string. |
| `place.name` | The primary display name of the place. |
| `place.latitude` | The latitude coordinate of the place in decimal degrees WGS 84. |
| `place.longitude` | The longitude coordinate of the place in decimal degrees WGS 84. |
| `place.confidence` | A floating-point score representing the certainty of the place's existence and attributes. |
| `place.addresses[].freeform` | The street-level address string of the location. |
| `place.phones[]` | Telephone numbers associated with the place in E.164 or national format. |
| `place.sources[].dataset` | The originating dataset name providing the entity or specific property. |
| `release` | The version identifier of the Overture Maps release containing this record. |

### Notes

- The required `id` parameter must be a valid GERS UUID, which can be acquired from spatial endpoints like [overture-maps/places-in-bbox](/apis/overture-maps/places-in-bbox).
- Attributes without available data, such as `category`, `operating_status`, or `websites`, return as empty arrays or `null`.
- Each record lists specific attribution and licensing details inside the `sources` array corresponding to the datasets that contributed to the record.
- Data comes from Overture Maps and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/overture-maps/place.json`](../../../catalog/models/overture-maps/place.json) · Store page: https://www.sandbase.ai/model/overture-maps/place
