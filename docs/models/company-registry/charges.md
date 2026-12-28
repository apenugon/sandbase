# Company Registry Mortgages and Charges API: pricing, parameters and code examples

`company-registry/charges` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fcharges#inspect)

**Price:** $0.004791 per run in this example (actual price may vary) · **Modes:** sync

List registered mortgages and charges for a UK company using its official company number.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcharges#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcharges#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/charges", "company_id": "00445790"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/charges', {'company_id': '00445790'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/charges", {
  "company_id": "00445790"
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
	result, err := c.Run(ctx, "company-registry/charges", sandbase.Params{
		"company_id": "00445790",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/charges` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `company_id` | string | yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified…  |

## Details

This endpoint returns up to 25 of the most recent mortgages and financial charges registered against a UK entity. It requires an official UK company registration number as input. You can also provide an optional limit parameter to cap the number of items returned.

### Use cases

- Audit outstanding debt and collateral claims during commercial due diligence.
- Verify whether previous charges are satisfied prior to closing an acquisition.
- Monitor secured liabilities and entitled parties for corporate credit risk assessment.
- Confirm assets pledged as security against historical financing agreements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/charges" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "00445790"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | Yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified number for tw, a UEN such as 197201770G for sg, or a KRS number of up to 10 digits for pl and pl_associations. The register's own page link works too. charges and filings take a UK number; commercial_register and trade_licenses take a Czech one. Other forms are rejected before any charge. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "charges",
  "count": 9,
  "platform": "company_registry",
  "results": [
    {
      "charge_id": "5QU1lSudRI2jTIfUv_AOVxfLxVE",
      "collected_at": "2026-12-27T14:48:07+00:00",
      "company_id": "00445790",
      "created_on": "2009-11-04",
      "delivered_on": "2009-11-06",
      "license": "UK Statutory / OGL v3.0",
      "particulars": "Right title benefit and interest in and to the account…",
      "persons_entitled": [
        "Tesco Trustee Company of Ireland Limited as Trustee of the Tesco Ireland Limited Senior Executive Pension Scheme"
      ],
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "UK Companies House Public Register",
      "status": "outstanding",
      "title": "Account security agreement",
      "url": "https://find-and-update.company-information.service.gov.uk/company/00445790/charges/5QU1lSudRI2jTIfUv_AOVxfLxVE"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].charge_id` | Unique identifier assigned to the registered charge. |
| `results[].title` | Title or instrument name of the security agreement. |
| `results[].status` | Current standing of the charge, such as outstanding or satisfied. |
| `results[].created_on` | Date the mortgage or charge instrument took effect. |
| `results[].delivered_on` | Date the documentation arrived at the registrar. |
| `results[].particulars` | Summary of the assets, property, or accounts covered by the security. |
| `results[].persons_entitled[]` | Names of lenders, trustees, or entities holding an interest in the charge. |
| `results[].source_registry` | Name of the government register where the charge is recorded. |

### Notes

- Input company_id requires an official UK company number, such as 00445790 or SC001111.
- If a company has no mortgages or charges on file, the endpoint returns an empty results list.
- The limit parameter caps the returned records to at most the specified number.

### Pricing

$0.004791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/charges.json`](../../../catalog/models/company-registry/charges.json) · Store page: https://www.sandbase.ai/model/company-registry/charges
