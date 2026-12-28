# Company Registry Czech Commercial Register Entry API: pricing, parameters and code examples

`company-registry/commercial-register` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fcommercial-register#inspect)

**Price:** $0.001791 per run in this example (actual price may vary) · **Modes:** sync

Look up official Czech Commercial Register records for an entity using its identification number. Returns capital amounts, share breakdowns, court file references, and active members of statutory bodies.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001791 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001791)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcommercial-register#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcommercial-register#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/commercial-register", "company_id": "00177041"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/commercial-register', {'company_id': '00177041'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/commercial-register", {
  "company_id": "00177041"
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
	result, err := c.Run(ctx, "company-registry/commercial-register", sandbase.Params{
		"company_id": "00177041",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/commercial-register` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `company_id` | string | yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified…  |

## Details

This endpoint retrieves an organization's public record from the Czech Commercial Register. It requires a Czech company identification number (IČO) of up to eight digits. The resulting data includes governance structures, court registration references, registered capital, and executive members.

### Use cases

- Verify active statutory board members and legal representatives during counterparty checks.
- Review corporate capital structure and share classes before completing a deal.
- Obtain official court file references to track regional court archive records.
- Confirm the registered governance model and legal name of Czech suppliers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/commercial-register" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"company_id": "00177041"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `company_id` | string | Yes | The company's official number in the chosen register: a 20-character LEI for gleif, a company number such as 00445790 or SC001111 for uk, a 9-digit SIREN for fr, an IČO of up to 8 digits for cz, an 8-digit unified number for tw, a UEN such as 197201770G for sg, or a KRS number of up to 10 digits for pl and pl_associations. The register's own page link works too. charges and filings take a UK number; commercial_register and trade_licenses take a Czech one. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "commercial_register",
  "platform": "company_registry",
  "results": {
    "collected_at": "2026-12-27T14:48:09+00:00",
    "company_id": "00177041",
    "court_file_ref": "MSPH B 332",
    "governance_model": "DUAL",
    "license": "CZ Open Data",
    "name": "Škoda Auto a.s.",
    "platform": "company_registry",
    "registered_capital_amount": 16708850000,
    "registered_capital_currency": "CZK",
    "registry_type": "OR",
    "share_classes": [
      {
        "count": 1670885,
        "currency": "CZK",
        "nominal_value": 10000,
        "share_form": "ZAKNIHOVANA",
        "share_type": "NA_JMENO"
      }
    ],
    "source_registry": "Czech Republic ARES (Ministry of Finance)",
    "status": "aktivni",
    "statutory_bodies": [
      {
        "members": [
          {
            "name": "HOLGER PETERS",
            "officer_type": "individual",
            "role": "člen představenstva"
          }
        ],
        "organ_name": "Statutární orgán - představenstvo"
      }
    ],
    "updated_at": "2026-10-16",
    "url": "https://ares.gov.cz/ekonomicke-subjekty/detail/00177041"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.court_file_ref` | Official court file reference number assigned in the Commercial Register. |
| `results.registered_capital_amount` | Total monetary amount of registered capital recorded for the entity. |
| `results.registered_capital_currency` | Currency denomination for the registered capital amount. |
| `results.share_classes[].count` | Number of shares issued in this class. |
| `results.share_classes[].nominal_value` | Nominal value per share in this class. |
| `results.statutory_bodies[].organ_name` | Name of the governing body or executive committee. |
| `results.statutory_bodies[].members[].name` | Full legal name of the appointed officer or member. |
| `results.statutory_bodies[].members[].role` | Official position or capacity held by the individual in the governing body. |

### Notes

- Provide an IČO of up to eight digits or the register's direct URL in the company_id field.
- Queries for numbers with no existing registry entry yield an empty result object.
- Birth dates, residential addresses, and personal contact details are excluded from the output.
- Official records reflect information as filed without independent matching of identical names across entities.

### Pricing

$0.001791 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/commercial-register.json`](../../../catalog/models/company-registry/commercial-register.json) · Store page: https://www.sandbase.ai/model/company-registry/commercial-register
