# Companies House Dissolved Search API: pricing, parameters and code examples

`companies-house/dissolved-search` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/companies-house.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=companies-house%2Fdissolved-search#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Search the historic 1989–2009 dissolved-company index by name, previous name or alphabetical window.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Fdissolved-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Fdissolved-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/dissolved-search", "query": "tesco"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/dissolved-search', {'query': 'tesco'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("companies-house/dissolved-search", {
  "query": "tesco"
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
	result, err := c.Run(ctx, "companies-house/dissolved-search", sandbase.Params{
		"query": "tesco",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/companies-house/dissolved-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `mode` | string |  | Mode.  |
| `page` | number |  | One page per call. 1000 is a tool request bound, not a guarantee of source coverage.  |
| `query` | string | yes | Query.  |
| `search_after` | string |  | Search after.  |
| `search_before` | string |  | Search before.  |

## Details

This API queries the historical index of UK companies dissolved between 1989 and 2009. It takes a company name or search term alongside optional pagination and mode filters to return matching dissolved entity records. Each result includes basic company metadata such as company numbers, key dates, and dissolved report availability.

### Use cases

- Verify the dissolution date and registration history of legacy UK businesses closed between 1989 and 2009.
- Check historical company names to resolve legacy corporate lineage or predecessor entities.
- Investigate historic company numbers to confirm former registered office addresses.
- Determine whether formal dissolved company reports are available to download or require authentication.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/dissolved-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "tesco"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `mode` | string | No | Mode. |
| `page` | number | No | One page per call. 1000 is a tool request bound, not a guarantee of source coverage. |
| `query` | string | Yes | Query. |
| `search_after` | string | No | Search after. |
| `search_before` | string | No | Search before. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coverage_from": "1989-01-01",
  "coverage_to": "2009-12-31",
  "mode": "name_at_dissolution",
  "observed_at_ms": 1797128928907,
  "pagination": {
    "end_reason": null,
    "limited_by_source": false,
    "next_cursor": null,
    "next_page": 2,
    "next_url": "https://find-and-update.company-information.service.gov.uk/dissolved-search/get-results?companyName=tesco&changedName=name-at-dissolution&page=2",
    "page": 1,
    "previous_cursor": null,
    "previous_page": null,
    "previous_url": null,
    "source_result_limit": null,
    "total_reported": null
  },
  "records": [
    {
      "address": null,
      "company_number": "01597473",
      "dissolved_on": "11 Feb 1992",
      "incorporated_on": "12 Nov 1981",
      "name": "TESCO (ECONOMY) LTD.",
      "previous_name": null,
      "report_state": "unavailable",
      "report_url": null
    }
  ],
  "returned": 20,
  "source_url": "https://find-and-update.company-information.service.gov.uk/dissolved-search/get-results?companyName=tesco&changedName=name-at-dissolution&page=1",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `coverage_from` | The earliest dissolution date covered by this index in YYYY-MM-DD format (1989-01-01). |
| `coverage_to` | The latest dissolution date covered by this index in YYYY-MM-DD format (2009-12-31). |
| `mode` | The search mode used to match names, such as name_at_dissolution. |
| `pagination.page` | The current page number of the search results. |
| `pagination.next_page` | The next page number for subsequent results, or null if no further pages exist. |
| `records[].company_number` | The unique official registration number assigned to the dissolved company. |
| `records[].name` | The full registered name of the company at the time of dissolution. |
| `records[].dissolved_on` | The date the company was dissolved, formatted as DD Mon YYYY. |
| `records[].incorporated_on` | The date the company was incorporated, formatted as DD Mon YYYY. |
| `records[].report_state` | The availability status of the dissolved company report, such as unavailable or authentication_required. |

### Notes

- Coverage is strictly limited to companies dissolved between January 1, 1989, and December 31, 2009; use [companies-house/search](/apis/companies-house/search) for active entities or more recent dissolutions.
- Pagination can be navigated using numerical page parameters or the cursor fields (search_before and search_after).
- Report download links in `records[].report_url` may require an authenticated session on Companies House or may be completely unavailable for certain records.
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/dissolved-search.json`](../../../catalog/models/companies-house/dissolved-search.json) · Store page: https://www.sandbase.ai/model/companies-house/dissolved-search
