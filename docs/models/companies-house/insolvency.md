# Companies House Insolvency API: pricing, parameters and code examples

`companies-house/insolvency` · data API · Companies House · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/companies-house.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=companies-house%2Finsolvency#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Read published insolvency cases for a company with an available insolvency page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Finsolvency#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=companies-house%2Finsolvency#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "companies-house/insolvency", "company_number": "03782379"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('companies-house/insolvency', {'company_number': '03782379'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("companies-house/insolvency", {
  "company_number": "03782379"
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
	result, err := c.Run(ctx, "companies-house/insolvency", sandbase.Params{
		"company_number": "03782379",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/companies-house/insolvency` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_number` | string | yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$.  |

## Details

This API retrieves published insolvency proceedings for a UK company, detailing liquidation cases, key filing dates, and appointed insolvency practitioners. It requires an eight-character company number with leading zeros and uppercase prefixes preserved.

### Use cases

- Checking potential business partners or suppliers for compulsory liquidation and winding-up orders.
- Extracting insolvency practitioner contact details to lodge creditor claims.
- Auditing corporate distress history and petition dates during due diligence.
- Tracking insolvency event milestones for high-risk accounts in credit monitoring workflows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/companies-house/insolvency" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_number": "03782379"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_number` | string | Yes | Eight-character company number, retaining prefixes and leading zeros. Pattern: ^[A-Z0-9]{8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "company_name": "CARILLION PLC",
  "company_number": "03782379",
  "count_summary": "1 Insolvency case",
  "observed_at_ms": 1797262183119,
  "records": [
    {
      "case_number": 1,
      "description": "Case number 1 — Compulsory liquidation",
      "fields": [
        {
          "label": "Petition date",
          "value": "15 January 2018"
        }
      ]
    }
  ],
  "returned": 1,
  "source_url": "https://find-and-update.company-information.service.gov.uk/company/03782379/insolvency",
  "state": "found"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `company_name` | The official registered name of the company. |
| `company_number` | The eight-character alphanumeric company registration identifier. |
| `count_summary` | A brief text summary of the total number of insolvency cases recorded. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the record was observed. |
| `records[].case_number` | The sequential integer identifier for the insolvency case. |
| `records[].description` | The case title describing the case number and insolvency procedure type. |
| `records[].fields[].label` | The title of a case detail field, such as petition date or practitioner. |
| `records[].fields[].value` | The text value or date associated with the case detail field. |
| `returned` | The count of insolvency case records returned in this response. |
| `state` | The search outcome status, such as "found". |

### Notes

- The `company_number` parameter must match the eight-character pattern `^[A-Z0-9]{8}$`, maintaining uppercase letters and leading zeros.
- An unavailable insolvency record or route does not guarantee the absence of insolvency proceedings.
- To review broader corporate status or secured debts, check [Company Profile](/apis/companies-house/company) and [Charges](/apis/companies-house/charges).
- Data comes from Companies House and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/companies-house/insolvency.json`](../../../catalog/models/companies-house/insolvency.json) · Store page: https://www.sandbase.ai/model/companies-house/insolvency
