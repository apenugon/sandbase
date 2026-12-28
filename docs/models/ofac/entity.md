# OFAC Sanctions Entity API: pricing, parameters and code examples

`ofac/entity` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ofac.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ofac%2Fentity#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have an OFAC entity id (from `search`, `record` or elsewhere) and want the structured, machine-readable record instead of the HTML details page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ofac%2Fentity#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ofac%2Fentity#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/entity", "entity_id": "17250"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/entity', {'entity_id': '17250'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ofac/entity", {
  "entity_id": "17250"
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
	result, err := c.Run(ctx, "ofac/entity", sandbase.Params{
		"entity_id": "17250",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ofac/entity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | OFAC entity id as digits ('17250') or a pasted /entities/{id} or Details.aspx?id= URL.  |

## Details

This API retrieves the complete structured record for an individual or organization listed on the OFAC Sanctions List Service using its entity ID. It returns detailed identity profiles including primary names, aliases, addresses, features, identity documents, legal authorities, and associated sanctions programs. It requires an OFAC entity identifier passed as numeric digits or an OFAC entity URL.

### Use cases

- Look up machine-readable details for a target discovered through [ofac/search](/apis/ofac/search).
- Extract official registration numbers, tax IDs, and gazette identifiers for entity resolution pipelines.
- Identify specific sanctions programs, directives, and legal authorities applicable to a sanctioned company.
- Parse structured address parts and alternate name scripts for risk assessments and compliance reviews.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/entity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "17250"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | OFAC entity id as digits ('17250') or a pasted /entities/{id} or Details.aspx?id= URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "addresses": [
    {
      "address_id": 26288,
      "country": "Russia",
      "parts": [
        {
          "type": "ADDRESS1",
          "value": "2/3 Lakhtinsky Avenue"
        }
      ]
    }
  ],
  "data_as_of": "2026-12-13T16:23:09.0736504-05:00",
  "entity_id": 17250,
  "entity_type": "Entity",
  "features": [
    {
      "date_from": null,
      "date_to": null,
      "feature_id": 16147,
      "is_primary": true,
      "type": "Executive Order 13662 Directive Determination -",
      "value": "Subject to Directive 4"
    }
  ],
  "identity_documents": [
    {
      "document_id": 9668,
      "document_number": "00040778",
      "expiration_date": null,
      "is_valid": true,
      "issue_date": null,
      "issuing_country": "Russia",
      "type": "Government Gazette Number"
    }
  ],
  "identity_id": 8994,
  "legal_authorities": [
    "Executive Order 13662 (Ukraine)"
  ],
  "names": [
    {
      "alias_type": null,
      "is_low_quality": false,
      "is_primary": true,
      "name_id": 26547,
      "translations": [
        {
          "formatted_first_name": null,
          "formatted_full_name": "PUBLIC JOINT STOCK COMPANY GAZPROM",
          "formatted_last_name": "PUBLIC JOINT STOCK COMPANY GAZPROM",
          "is_primary": true,
          "name_parts": [
            {
              "type": "Entity Name",
              "value": "Public Joint Stock Company Gazprom"
            }
          ],
          "script": "Latin"
        }
      ]
    }
  ],
  "observed_at_ms": 1797196989360,
  "remarks": "For more information on directives, please visit the following link: http://www.treasury.gov/resource-center/sanctions/Programs/Pages/ukraine.aspx#directives.",
  "sanctions_lists": [
    {
      "date_published": "2014-09-12",
      "name": "Sectoral Sanctions Identifications List"
    }
  ],
  "sanctions_programs": [
    "UKRAINE-EO13662"
  ],
  "sanctions_types": [
    "13662 Sectoral Directive 4"
  ],
  "source_url": "https://sanctionslistservice.ofac.treas.gov/entities/17250"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `entity_id` | The unique numerical identifier assigned to the entity by OFAC. |
| `entity_type` | The classification of the sanctioned record, such as 'Entity' or 'Individual'. |
| `names[].translations[].formatted_full_name` | The formatted full string representation of the name or alias in the specified script. |
| `addresses[].parts[].type` | The classification of the address segment, such as 'ADDRESS1', 'CITY', or 'POSTAL CODE'. |
| `features[].value` | The textual determination, instruction, or condition associated with the specific feature type. |
| `identity_documents[].document_number` | The identifier string for the document, such as a tax ID, gazette number, or registration code. |
| `sanctions_lists[].date_published` | The ISO 8601 publication date (YYYY-MM-DD) when the entity was placed on the named list. |
| `legal_authorities[]` | The legal instruments or executive orders establishing the sanctions coverage. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds indicating when the record snapshot was captured. |

### Notes

- Accepts `entity_id` as raw numeric digits (e.g., '17250') or full web URLs matching `/entities/{id}` or `Details.aspx?id=`.
- Returns a `not_found` error when the underlying service does not have a record corresponding to the provided ID.
- The dataset is intended for research rather than real-time transaction screening and may contain historically delisted records.
- Entity IDs can be retrieved programmatically using [ofac/search](/apis/ofac/search) or tracked alongside [ofac/record](/apis/ofac/record).
- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/entity.json`](../../../catalog/models/ofac/entity.json) · Store page: https://www.sandbase.ai/model/ofac/entity
