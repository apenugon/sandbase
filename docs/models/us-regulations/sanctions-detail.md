# US Regulations OFAC Sanctions Entry Details API: pricing, parameters and code examples

`us-regulations/sanctions-detail` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fsanctions-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up full details for a specific OFAC sanctions entry using its numeric identifier. Returns complete alias, address, program, and vessel records as cataloged by OFAC.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fsanctions-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fsanctions-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/sanctions-detail", "entity_id": "4238"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/sanctions-detail', {'entity_id': '4238'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/sanctions-detail", {
  "entity_id": "4238"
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
	result, err := c.Run(ctx, "us-regulations/sanctions-detail", sandbase.Params{
		"entity_id": "4238",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/sanctions-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | A numeric OFAC entry ID, the entity_id on sanctions_search and sanctions_vessels rows. An unknown ID returns an empty result.  |

## Details

This endpoint retrieves verbatim records for a single OFAC sanctions entry. It requires a numeric entity identifier and returns associated addresses, aliases, programs, and classification details. Unknown identifiers result in an empty response.

### Use cases

- Retrieve sanction program associations and aliases for an identified individual or entity.
- Inspect vessel ownership, call signs, and flag registrations listed on the SDN list.
- Cross-reference internal compliance records against official OFAC address listings.
- Verify the official list revision date for a designated sanctioned party.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/sanctions-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "4238"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | A numeric OFAC entry ID, the entity_id on sanctions_search and sanctions_vessels rows. An unknown ID returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "sanctions_detail",
  "platform": "us_regulations",
  "results": {
    "address_count": 1,
    "addresses": [
      {
        "add_num": "2237"
      }
    ],
    "alias_count": 0,
    "aliases": [],
    "attribution": "Official sanctions list data from U.S. Treasury OFAC (https://sanctionslistservice.ofac.treas.gov). Returned verbatim; this API does not perform identity mat...",
    "call_sign": "CL2192",
    "entity_id": "4238",
    "entity_type": "vessel",
    "gross_tonnage": "212",
    "license": "US-Public-Domain",
    "list_type": "sdn",
    "list_updated_at": "2026-12-18",
    "name": "MAR AZUL",
    "platform": "us_regulations",
    "program": "CUBA",
    "programs": [
      "CUBA"
    ],
    "source": "ofac",
    "vessel_flag": "Cuba",
    "vessel_owner": "Samir de Navegacion S.A.",
    "vessel_type": "Tug"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.entity_id` | The numeric identifier assigned to the sanctions entry. |
| `results.name` | The primary listed name of the sanctioned entity. |
| `results.entity_type` | The category of the entry, such as a vessel, individual, or entity. |
| `results.list_type` | The specific sanctions list where the record appears, such as sdn. |
| `results.list_updated_at` | The release date associated with the OFAC list revision. |
| `results.programs[]` | Sanctions programs applied to the designated entry. |
| `results.addresses[].add_num` | The record number assigned to a specific listed address. |
| `results.vessel_flag` | The country flag associated with a sanctioned vessel. |
| `results.vessel_owner` | The registered owner name associated with a sanctioned vessel. |

### Notes

- Provide a numeric OFAC entry ID as a string in the entity_id parameter.
- An unrecognized entity_id returns an empty result.
- Entries reflect verbatim OFAC records without automated identity matching.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/sanctions-detail.json`](../../../catalog/models/us-regulations/sanctions-detail.json) · Store page: https://www.sandbase.ai/model/us-regulations/sanctions-detail
