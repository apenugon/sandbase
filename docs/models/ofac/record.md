# OFAC Sanctions Record API: pricing, parameters and code examples

`ofac/record` · data API · OFAC · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ofac.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ofac%2Frecord#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have an entity_id from `search` (or an SLS entity id) and want the human-readable record as OFAC's search tool shows it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ofac%2Frecord#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ofac%2Frecord#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ofac/record", "entity_id": "17250"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ofac/record', {'entity_id': '17250'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ofac/record", {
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
	result, err := c.Run(ctx, "ofac/record", sandbase.Params{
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

Same call via the path form: `POST /v1/api/ofac/record` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | OFAC entity id as digits ('17250') or a pasted Details.aspx?id= URL.  |

## Details

This API retrieves the full details of an individual OFAC sanctions record as rendered on the official Sanctions List Search details page. It requires an OFAC entity ID or details page URL and returns names, aliases, addresses, regulatory programs, identification numbers, and remarks.

### Use cases

- Retrieve complete address and identification histories for an entity discovered through [ofac/search](/apis/ofac/search).
- Verify the specific sanctions programs and executive orders assigned to a restricted entity or individual.
- Extract alternate names and alias strength categories for customer watchlist screening.
- Cross-reference official tax IDs, registration numbers, and gazette numbers against onboarding records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ofac/record" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "17250"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | OFAC entity id as digits ('17250') or a pasted Details.aspx?id= URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "addresses": [
    {
      "address": "2/3 Lakhtinsky Avenue; Bldg. 1",
      "city": "St. Petersburg",
      "country": "Russia",
      "postal_code": "197229",
      "state_province": "Russia"
    }
  ],
  "aliases": [
    {
      "category": "strong",
      "name": "GAZPROM PAO",
      "type": "a.k.a."
    }
  ],
  "citizenship": null,
  "date_of_birth": null,
  "detail_url": "https://sanctionssearch.ofac.treas.gov/Details.aspx?id=17250",
  "entity_id": 17250,
  "first_name": null,
  "identifications": [
    {
      "country": "Russia",
      "expire_date": null,
      "id_number": "00040778",
      "issue_date": null,
      "type": "Government Gazette Number"
    }
  ],
  "last_name": null,
  "list": "Non-SDN",
  "name": "PUBLIC JOINT STOCK COMPANY GAZPROM",
  "nationality": null,
  "non_sdn_list_updated": "11/4/2026 12:33:06 PM",
  "observed_at_ms": 1797196988591,
  "other_fields": [],
  "place_of_birth": null,
  "programs": [
    "UKRAINE-EO13662"
  ],
  "remarks": "For more information on directives, please visit the following link: http://www.treasury.gov/resource-center/sanctions/Programs/Pages/ukraine.aspx#directives.",
  "sdn_list_updated": "12/10/2026 10:01:51 AM",
  "title": null,
  "type": "Entity"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `entity_id` | The numeric identifier assigned to the record by OFAC. |
| `name` | The primary entity name, or the full name for individuals. |
| `type` | The target classification, such as 'Entity', 'Individual', 'Vessel', or 'Aircraft'. |
| `list` | The sanctions list category the entry belongs to, such as 'SDN' or 'Non-SDN'. |
| `programs[]` | The sanctions programs or executive orders governing the entry. |
| `addresses[].address` | Street address or postal box line for the location entry. |
| `aliases[].name` | Alternative name or spelling recorded for the entity. |
| `aliases[].category` | The strength categorization of the alias, such as 'strong'. |
| `identifications[].id_number` | The identification value, such as a Tax ID or registration number. |
| `identifications[].type` | The document or identification type, such as 'Government Gazette Number' or 'Tax ID No.'. |

### Notes

- The `entity_id` parameter accepts either a string of digits (e.g., '17250') or a full 'Details.aspx?id=' URL.
- Requests for invalid or unknown entity IDs return a `not_found` error when OFAC redirects to an error page.
- Dates in the response retain their source text formatting, such as '11/4/2026 12:33:06 PM' or '19 Jan 1960'.
- Data comes from OFAC Sanctions and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ofac/record.json`](../../../catalog/models/ofac/record.json) · Store page: https://www.sandbase.ai/model/ofac/record
