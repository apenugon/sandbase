# Florida Sunbiz Fictitious Names by Owner API: pricing, parameters and code examples

`sunbiz/fictitious-names-by-owner` · data API · Florida Sunbiz · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/florida-sunbiz.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=sunbiz%2Ffictitious-names-by-owner#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Reverse lookup: from a Florida entity (document number or FEI/EIN) to the trade names it operates under.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=sunbiz%2Ffictitious-names-by-owner#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=sunbiz%2Ffictitious-names-by-owner#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sunbiz/fictitious-names-by-owner", "document_number": "P18000024094"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('sunbiz/fictitious-names-by-owner', {'document_number': 'P18000024094'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("sunbiz/fictitious-names-by-owner", {
  "document_number": "P18000024094"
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
	result, err := c.Run(ctx, "sunbiz/fictitious-names-by-owner", sandbase.Params{
		"document_number": "P18000024094",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/sunbiz/fictitious-names-by-owner` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Unmodified next_cursor from a preceding response, when the source split the list.  |
| `fei_ein` | string |  | Owner's FEI/EIN, 9 digits with or without the hyphen. Pattern: ^[0-9]{2}-?[0-9]{7}$.  |
| `document_number` | string |  | Owner's Florida entity document number, e.g. P18000024094. Pattern: ^[A-Za-z0-9]{1,12}$.  |

## Details

This API lists all Florida fictitious names (DBAs) registered to a specific business entity. It requires either the owner's Florida entity document number or the owner's federal FEI/EIN identifier.

### Use cases

- Identify all trade names or DBAs operated by a specific Florida corporation or LLC.
- Verify whether a business entity actively maintains registrations for secondary brand names.
- Map corporate entity structures by linking known EINs to operating trade names.
- Audit an organization's Florida fictitious name portfolio for expired or active registrations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/sunbiz/fictitious-names-by-owner" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"document_number": "P18000024094"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Unmodified next_cursor from a preceding response, when the source split the list. |
| `document_number` | string | No | Owner's Florida entity document number, e.g. P18000024094. Pattern: ^[A-Za-z0-9]{1,12}$. |
| `fei_ein` | string | No | Owner's FEI/EIN, 9 digits with or without the hyphen. Pattern: ^[0-9]{2}-?[0-9]{7}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "list_title": "Fictitious Name Owner Document Number List",
  "next_cursor": null,
  "observed_at_ms": 1797262520130,
  "owner_document_number": "P18000024094",
  "owner_fei_ein": null,
  "previous_cursor": null,
  "records": [
    {
      "address": "174 GLADES ROAD",
      "city": "BOCA RATON",
      "county": "PALM BEACH",
      "name": "BOCA SIGNWORKS",
      "registration_number": "G18000051189",
      "source_url": "https://dos.sunbiz.org/scripts/ficidet.exe?action=DETCHR&docnum=G18000051189&chrnum=P18000024094&seq=000000001&rdocnum=G18000051189&rchrnum=P18000024094&rseq...",
      "state": "FL",
      "status": "E"
    }
  ],
  "scope": "Every fictitious name the Florida registry links to this owner identifier, as listed by the source; status letters are the source's (A active, E expired obse...",
  "source_url": "https://dos.sunbiz.org/scripts/ficchrl.exe"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `list_title` | Title describing the source registry listing type. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the record was retrieved. |
| `owner_document_number` | The Florida Department of State document number of the owning entity, if queried by document number. |
| `records[].name` | The registered fictitious name or DBA associated with the owner. |
| `records[].registration_number` | The Florida registration number assigned to the fictitious name record. |
| `records[].status` | Status code for the fictitious name registration, such as 'A' for active or 'E' for expired. |
| `records[].county` | Florida county where the fictitious name registration is filed. |
| `records[].source_url` | Direct URL to the official Florida Sunbiz detail page for the fictitious name registration. |
| `next_cursor` | Opaque cursor string used to fetch the next page of results, or null if no further pages exist. |

### Notes

- Provide exactly one lookup identifier: either `document_number` (1 to 12 alphanumeric characters) or `fei_ein` (9 digits, with or without a hyphen).
- Returns a `not_found` error if the registry has no fictitious names listed for the identifier; the source does not differentiate between an invalid identifier and an entity with zero registered DBAs.
- Use the `cursor` parameter with the exact string from `next_cursor` to retrieve subsequent pages for entities with large numbers of DBAs.
- To obtain detailed corporate data for the owning entity before querying DBAs, use [sunbiz/entity](/apis/sunbiz/entity).
- Data comes from Florida Sunbiz and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/sunbiz/fictitious-names-by-owner.json`](../../../catalog/models/sunbiz/fictitious-names-by-owner.json) · Store page: https://www.sandbase.ai/model/sunbiz/fictitious-names-by-owner
