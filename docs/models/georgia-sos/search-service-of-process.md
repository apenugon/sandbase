# Georgia Corporations Search Service of Process API: pricing, parameters and code examples

`georgia-sos/search-service-of-process` · data API · Georgia Secretary of State · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/georgia-secretary-of-state.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=georgia-sos%2Fsearch-service-of-process#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To find lawsuits served on the Secretary of State as agent for a Georgia entity, by defendant or plaintiff name.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=georgia-sos%2Fsearch-service-of-process#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=georgia-sos%2Fsearch-service-of-process#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georgia-sos/search-service-of-process", "query": "Delta Air Lines"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('georgia-sos/search-service-of-process', {'query': 'Delta Air Lines'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("georgia-sos/search-service-of-process", {
  "query": "Delta Air Lines"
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
	result, err := c.Run(ctx, "georgia-sos/search-service-of-process", sandbase.Params{
		"query": "Delta Air Lines",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/georgia-sos/search-service-of-process` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based results page, 25 rows per page.  |
| `match` | string |  | Match.  |
| `query` | string | yes | Query.  |
| `search_type` | string |  | Search type.  |

## Details

This API queries the Georgia Secretary of State service-of-process register to return lawsuits served on the state as an agent for business entities. It accepts a search term along with options for match mode, search category, and page number, returning matching court filings and registry metadata.

### Use cases

- Check whether a Georgia corporation has been served with active litigation through the Secretary of State.
- Look up case captions and civil action numbers filed by a specific plaintiff.
- Verify the statutory authority cited when process was served on a corporate defendant.
- Monitor legal filings against a company using its SOP control number or entity name.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/georgia-sos/search-service-of-process" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Delta Air Lines"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `match` | string | No | Match. |
| `page` | number | No | 1-based results page, 25 rows per page. |
| `query` | string | Yes | Query. |
| `search_type` | string | No | Search type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "match": "contains",
  "observed_at_ms": 1797167798499,
  "page": 1,
  "query": "Delta Air Lines",
  "results": [
    {
      "case": "Abraham Genuth vs. Delta Air Lines",
      "civil_action_number": "22MS171417",
      "control_number": "SOP-23073862",
      "court": "Magistrate Court Of Fulton County",
      "date_filed": "2023-03-31",
      "defendant_name": "Delta Air Lines",
      "filing_type": "Service of Process",
      "plaintiff_name": "Abraham Genuth",
      "sop_id": "3915360",
      "statutory_authority": "O.C.G.A. § 9-11-4(e)(1)"
    }
  ],
  "search_type": "defendant_name",
  "source_url": "https://ecorp.sos.ga.gov/SOPSearch",
  "total_pages": 1,
  "total_records": 2
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_records` | The total number of service-of-process records matching the search query. |
| `total_pages` | The total number of available pagination pages for the query. |
| `results[].control_number` | The unique Service of Process tracking identifier assigned by the state, prefixed with SOP-. |
| `results[].sop_id` | The internal numeric identifier assigned to the filing by the registry. |
| `results[].date_filed` | The date the service of process was recorded, formatted as YYYY-MM-DD. |
| `results[].case` | The standard case caption showing the parties involved in the action. |
| `results[].civil_action_number` | The docket or civil action number assigned by the presiding court. |
| `results[].court` | The name of the court where the civil action was filed. |
| `results[].statutory_authority` | The Official Code of Georgia Annotated (O.C.G.A.) statute under which service was executed. |

### Notes

- Pagination is 1-based and returns up to 25 records per page.
- Search types support querying by defendant name, plaintiff name, civil action number, or SOP registration number.
- Queries with no matching records return an empty `results` array with `total_records` set to 0.
- To look up the registered entity directly rather than its court process history, use [georgia-sos/search-businesses](/apis/georgia-sos/search-businesses).
- Data comes from Georgia Corporations and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/georgia-sos/search-service-of-process.json`](../../../catalog/models/georgia-sos/search-service-of-process.json) · Store page: https://www.sandbase.ai/model/georgia-sos/search-service-of-process
