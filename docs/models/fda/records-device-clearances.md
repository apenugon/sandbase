# FDA Records Device Clearances API: pricing, parameters and code examples

`fda/records-device-clearances` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fda.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fda%2Frecords-device-clearances#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Search device 510(k) submission decision records and resolve a k_number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecords-device-clearances#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fda%2Frecords-device-clearances#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-device-clearances"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-device-clearances', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fda/records-device-clearances", {});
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
	result, err := c.Run(ctx, "fda/records-device-clearances", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fda/records-device-clearances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

This API queries FDA 510(k) premarket notification records and resolves submission identifiers to specific clearance determinations. It accepts either an openFDA-formatted query string or an exact submission record ID, along with pagination parameters. Not every returned record represents a cleared device; each entry includes formal decision codes and dates indicating the final outcome.

### Use cases

- Look up the determination status and clearance date for a known 510(k) tracking number (k_number).
- Search cleared devices by applicant name to compile competitive product portfolios.
- Track devices reviewed within specific medical specialties or product codes like intravascular administration sets.
- Extract regulation numbers and classification details to verify predicate devices for new regulatory submissions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-device-clearances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `query` | string | No | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are preserved. Mutually exclusive with record_id. Omit both to browse source default order. |
| `record_id` | string | No | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "device_clearances",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-11-30",
  "next_skip": 5,
  "observed_at_ms": 1797196915685,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "address_1": "12744 San Fernando Rd.",
        "address_2": "",
        "advisory_committee": "HO",
        "advisory_committee_description": "General Hospital",
        "applicant": "Maersk Medical A/S",
        "city": "Sylmar",
        "clearance_type": "Traditional",
        "contact": "DON  SELVEY",
        "country_code": "US",
        "date_received": "1999-05-24",
        "decision_code": "SESE",
        "decision_date": "1999-06-25",
        "decision_description": "Substantially Equivalent",
        "device_name": "MAERSK MEDICAL CONTOUR INFUSION SET",
        "expedited_review_flag": "",
        "k_number": "K991759",
        "openfda": {
          "device_class": "2",
          "device_name": "Set, Administration, Intravascular",
          "fei_number": [
            ""
          ],
          "medical_specialty_description": "General Hospital",
          "registration_number": [
            ""
          ],
          "regulation_number": "880.5440"
        },
        "postal_code": "91342",
        "product_code": "FPA",
        "review_advisory_committee": "HO",
        "state": "CA",
        "statement_or_summary": "Summary",
        "third_party_flag": "N",
        "zip_code": "91342"
      },
      "record_id": "K991759",
      "source_url": "https://api.fda.gov/device/510k.json?search=k_number%3A%22K991759%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/device/510k.json?skip=0&limit=5",
  "total_matching": 176902
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].record_id` | The unique record identifier matching the 510(k) submission number. |
| `records[].data.k_number` | The FDA premarket notification tracking number, typically starting with 'K'. |
| `records[].data.device_name` | The proprietary or commercial name of the medical device submitted for review. |
| `records[].data.applicant` | The company, organization, or sponsor submitting the 510(k) notification. |
| `records[].data.decision_code` | The FDA decision outcome code, such as 'SESE' for substantially equivalent. |
| `records[].data.decision_date` | The date the FDA issued its formal determination on the submission, in YYYY-MM-DD format. |
| `records[].data.product_code` | The three-letter FDA product classification code assigned to the device. |
| `records[].data.openfda.device_class` | The risk-based regulatory classification assigned to the device (1, 2, or 3). |
| `records[].data.openfda.regulation_number` | The Code of Federal Regulations (CFR) section governing the device type. |
| `total_matching` | The total number of records matching the search criteria across the entire dataset. |

### Notes

- The `query` and `record_id` parameters are mutually exclusive; omitting both returns default dataset order.
- Do not URL-encode the `query` parameter or use '+' as a space; use explicit whitespace around boolean operators like 'AND', 'OR', and 'TO'.
- Pagination uses `limit` and `skip`, with `next_skip` in the response body indicating the offset for the next page.
- For high-risk devices approved through premarket approvals rather than 510(k) clearance, use [fda/devices-pma-approvals](/apis/fda/devices-pma-approvals).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-device-clearances.json`](../../../catalog/models/fda/records-device-clearances.json) · Store page: https://www.sandbase.ai/model/fda/records-device-clearances
