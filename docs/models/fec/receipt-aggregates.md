# FEC Receipt Aggregates API: pricing, parameters and code examples

`fec/receipt-aggregates` · data API · FEC · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fec.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fec%2Freceipt-aggregates#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Where a committee's individual money comes from: small versus large donors, top states or top employers.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fec%2Freceipt-aggregates#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fec%2Freceipt-aggregates#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fec/receipt-aggregates", "by": "size", "committee_id": "C00500843"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fec/receipt-aggregates', {'by': 'size', 'committee_id': 'C00500843'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fec/receipt-aggregates", {
  "by": "size",
  "committee_id": "C00500843"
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
	result, err := c.Run(ctx, "fec/receipt-aggregates", sandbase.Params{
		"by": "size",
		"committee_id": "C00500843",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fec/receipt-aggregates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `by` | string | yes | size, state or employer.  |
| `page` | number |  | 1-based page; pass the previous next_page with the same filters.  |
| `cycle` | number |  | Two-year election cycle, named by its even year: 2024 covers 2023-2024.  |
| `state` | string |  | by=state only: one state. Pattern: ^[A-Za-z]{2}$.  |
| `employer` | string |  | by=employer only: employer name search. Pattern: \S.  |
| `per_page` | number |  | Rows per page, 1 to 100.  |
| `committee_id` | string | yes | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$.  |

## Details

The FEC Receipt Aggregates API returns summarized individual campaign contributions for a specified political committee across two-year election cycles. Data can be aggregated into five contribution size buckets, by contributor state, or by contributor employer, showing aggregate dollar amounts and transaction counts. Requests require a committee ID and an aggregation dimension, with optional filters for election cycle, state, or employer.

### Use cases

- Identify the top geographic states generating individual contributions for a candidate's committee.
- Analyze which employer workforces contribute the most financial support to a targeted campaign.
- Track shifts in small versus large donor funding patterns for a committee across multiple election cycles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fec/receipt-aggregates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"by": "size", "committee_id": "C00500843"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `by` | string | Yes | size, state or employer. |
| `committee_id` | string | Yes | FEC committee ID, e.g. C00500843. Pattern: ^[Cc][0-9]{8}$. |
| `cycle` | number | No | Two-year election cycle, named by its even year: 2024 covers 2023-2024. |
| `employer` | string | No | by=employer only: employer name search. Pattern: \S. |
| `page` | number | No | 1-based page; pass the previous next_page with the same filters. |
| `per_page` | number | No | Rows per page, 1 to 100. |
| `state` | string | No | by=state only: one state. Pattern: ^[A-Za-z]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count_is_exact": true,
  "next_page": 2,
  "observed_at_ms": 1797128242440,
  "page": 1,
  "per_page": 10,
  "records": [
    {
      "committee_id": "C00500843",
      "count": null,
      "cycle": 2024,
      "size": 0,
      "total": 7356111.21
    }
  ],
  "source_url": "https://api.open.fec.gov/v1/schedules/schedule_a/by_size/?committee_id=C00500843&sort=size&page=1&per_page=10",
  "total_count": 40,
  "total_pages": 4
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count_is_exact` | Indicates whether the returned total_count represents an exact number of matching records. |
| `next_page` | The page number to pass in subsequent requests to retrieve the next set of results, or null if on the last page. |
| `page` | The current 1-based page number of the returned result set. |
| `per_page` | The number of records requested per page, ranging from 1 to 100. |
| `records[].committee_id` | The nine-character FEC identifier of the committee receiving the contributions. |
| `records[].cycle` | The two-year election cycle represented by its ending even year. |
| `records[].total` | The aggregate sum of individual contributions in US dollars for the given bucket and cycle. |
| `records[].count` | The total number of individual contributions in this bucket, which may be null for certain aggregate views such as unitemized sums. |
| `total_pages` | The total number of available pages based on total_count and per_page. |

### Notes

- The 'by' parameter accepts 'size', 'state', or 'employer', with the 'state' parameter restricted to two-letter state codes and 'employer' supporting text search.
- Pagination uses 1-based page numbering with a maximum of 100 records per page; pass the returned 'next_page' value to fetch the subsequent page.
- For overall financial summaries of a committee rather than individual contribution breakdowns, use [fec/committee-totals](/apis/fec/committee-totals).
- Data comes from FEC and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fec/receipt-aggregates.json`](../../../catalog/models/fec/receipt-aggregates.json) · Store page: https://www.sandbase.ai/model/fec/receipt-aggregates
