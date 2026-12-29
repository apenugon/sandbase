# BBB Complaints API: pricing, parameters and code examples

`bbb/complaints` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/bbb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bbb%2Fcomplaints#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

One page (10) of the public complaint history for a BBB business identified by profile URL or bbb_id + business_id: complaint type, status, date, redacted text and business/consumer responses, with per-type and…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bbb%2Fcomplaints#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bbb%2Fcomplaints#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/complaints", "bbb_id": "0825", "business_id": "90019908"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/complaints', {'bbb_id': '0825', 'business_id': '90019908'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bbb/complaints", {
  "bbb_id": "0825",
  "business_id": "90019908"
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
	result, err := c.Run(ctx, "bbb/complaints", sandbase.Params{
		"bbb_id": "0825",
		"business_id": "90019908",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bbb/complaints` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS www.bbb.org/{us\|ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id.  |
| `page` | number |  | Page number, 1 to 100 (10 per page, newest first).  |
| `bbb_id` | string |  | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id.  |
| `status` | string |  | BBB complaint status slug as returned in filters.status.  |
| `country` | string |  | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone.  |
| `business_id` | string |  | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id.  |
| `complaint_type` | string |  | BBB complaint type slug as returned in filters.type.  |

## Details

The BBB Complaints API returns paginated public complaint records and aggregate dispute metrics for a business listed on the Better Business Bureau. It requires either a full BBB business profile URL or a combination of bbb_id and business_id. The response provides complaint text, resolution statuses, business responses, and summary counts for the past 12 months and 3 years.

### Use cases

- Evaluating vendor reliability and dispute resolution history before signing supplier contracts.
- Auditing recurring customer service or product defect complaints filed against specific competitors.
- Tracking longitudinal dispute trends by monitoring complaint counts over 12-month and 3-year windows.
- Filtering consumer complaints by specific issue categories or resolution statuses for brand risk assessments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/complaints" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbb_id": "0825", "business_id": "90019908"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | HTTPS www.bbb.org/{us/ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id. |
| `bbb_id` | string | No | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id. |
| `business_id` | string | No | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id. |
| `country` | string | No | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone. |
| `page` | number | No | Page number, 1 to 100 (10 per page, newest first). |
| `complaint_type` | string | No | BBB complaint type slug as returned in filters.type. |
| `status` | string | No | BBB complaint status slug as returned in filters.status. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "applied_filters": {
    "status": null,
    "type": null
  },
  "bbb_id": "0825",
  "business_id": "90019908",
  "complaints": [],
  "complaints_summary": {
    "closed_past_12_months": 0,
    "closed_past_3_years": 0,
    "total": 0
  },
  "count": 0,
  "filters": {
    "status": [],
    "type": []
  },
  "has_more": false,
  "name": "Fiducia Roofing & Restoration",
  "observed_at_ms": 1797262232274,
  "page": 1,
  "page_size": 10,
  "rating": null,
  "source_url": "https://www.bbb.org/us/tx/austin/profile/roofing-contractors/fiducia-roofing-restoration-0825-90019908/complaints?page=1",
  "total_found": 0,
  "total_hidden": 0,
  "total_pages": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `complaints_summary.total` | Total count of complaints recorded on the profile across all time. |
| `complaints_summary.closed_past_12_months` | Number of complaints closed within the last 12 months. |
| `complaints_summary.closed_past_3_years` | Number of complaints closed within the last 3 years. |
| `page` | Current page number of the returned results. |
| `page_size` | Maximum number of complaint records returned per page (fixed at 10). |
| `total_pages` | Total number of complaint pages available for the business. |
| `source_url` | Direct URL to the business's public complaints page on bbb.org. |
| `observed_at_ms` | Unix timestamp in milliseconds when the complaint data was recorded. |

### Notes

- Businesses can be identified by passing either a profile url or both bbb_id and business_id, which can be discovered using [bbb/search](search.md).
- Results return up to 10 complaints per page sorted newest first, with pagination supported up to page 100.
- Queries can be filtered by complaint_type and status using slugs provided in the filters object.
- When a business has no complaint history, complaints is empty and summary values evaluate to 0.
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/complaints.json`](../../../catalog/models/bbb/complaints.json) · Store page: https://www.sandbase.ai/model/bbb/complaints
