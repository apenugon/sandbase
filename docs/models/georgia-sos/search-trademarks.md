# Georgia Corporations Search Trademarks API: pricing, parameters and code examples

`georgia-sos/search-trademarks` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/georgia-secretary-of-state.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=georgia-sos%2Fsearch-trademarks#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To find Georgia state (not federal USPTO) trademark registrations by mark text or registrant.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=georgia-sos%2Fsearch-trademarks#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=georgia-sos%2Fsearch-trademarks#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/search-trademarks", "mark_name": "PEACH BOWL", "match": "contains"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/search-trademarks', {'mark_name': 'PEACH BOWL', 'match': 'contains'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("georgia-sos/search-trademarks", {
  "mark_name": "PEACH BOWL",
  "match": "contains"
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
	result, err := c.Run(ctx, "georgia-sos/search-trademarks", sandbase.Params{
		"mark_name": "PEACH BOWL",
		"match": "contains",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/georgia-sos/search-trademarks` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `match` | string |  | SearchCriteria applied to mark_name.  |
| `mark_name` | string |  | Mark text to search with `match`.  |
| `goods_class` | number |  | Georgia class of goods code (1-52).  |
| `services_class` | number |  | Georgia class of services code (1-8).  |
| `registrant_name` | string |  | Registrant name.  |
| `registration_number` | string |  | e.g. S-9878 or T-10224.  |

## Details

This API queries the Georgia Secretary of State trademark and service mark registry. It returns trademark records including registration numbers, mark types, classification codes, registrant names, and active statuses. Searches can be filtered by mark text, matching mode, registrant name, registration number, or classification codes.

### Use cases

- Verify if a specific trademark or service mark is registered at the state level in Georgia.
- Check existing brand names against registered marks to avoid regional trademark infringement.
- Audit all state trademarks and service marks held under a particular entity or registrant name.
- Screen state-registered marks within specific goods classes (1-52) or service classes (1-8).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/search-trademarks" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"mark_name": "PEACH BOWL", "match": "contains"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `goods_class` | number | No | Georgia class of goods code (1-52). |
| `mark_name` | string | No | Mark text to search with `match`. |
| `match` | string | No | SearchCriteria applied to mark_name. |
| `page` | number | No | Page. |
| `registrant_name` | string | No | Registrant name. |
| `registration_number` | string | No | e.g. S-9878 or T-10224. |
| `services_class` | number | No | Georgia class of services code (1-8). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "observed_at_ms": 1797262516713,
  "page": 1,
  "results": [
    {
      "class": "8",
      "mark_id": "46088",
      "mark_name": "\"PEACH BOWL & DESIGN\"",
      "mark_type": "Service Mark",
      "registrant_name": "PEACH BOWL,INC.",
      "registration_number": "S-8603",
      "status": "Inactive"
    }
  ],
  "source_url": "https://ecorp.sos.ga.gov/TrademarksSearch",
  "total_pages": 1,
  "total_records": 4
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the search was executed. |
| `page` | Current page number of the paginated results. |
| `total_pages` | Total number of available pages for the current search query. |
| `total_records` | Total count of mark records matching the search criteria. |
| `results[].mark_id` | Internal database identifier assigned to the mark record. |
| `results[].mark_name` | Name or text description of the registered mark, including design designations if applicable. |
| `results[].mark_type` | Classification of the mark type, such as 'Trademark' or 'Service Mark'. |
| `results[].registration_number` | State registration number, prefixed with 'S-' for service marks or 'T-' for trademarks. |
| `results[].class` | Class code assigned to the mark, covering goods (1-52) or services (1-8). |
| `results[].registrant_name` | Legal name of the entity or individual holding the registration. |

### Notes

- This endpoint searches Georgia state registrations only; it does not query federal USPTO marks.
- Results return up to 25 records per page, and queries yielding no matches return an empty `results` array with 0 `total_records`.
- To look up entity details for business registrants, refer to [georgia-sos/search-businesses](/apis/georgia-sos/search-businesses).
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-trademarks.json`](../../../catalog/models/georgia-sos/search-trademarks.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-trademarks
