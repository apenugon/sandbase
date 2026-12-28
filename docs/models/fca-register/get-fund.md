# FCA Register Get Fund API: pricing, parameters and code examples

`fca-register/get-fund` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/fca.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=fca-register%2Fget-fund#inspect)

**Price:** about $0.01 per call · **Modes:** sync

You have a fund_id (from search_funds, a sub-fund list or a register URL) and need the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=fca-register%2Fget-fund#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=fca-register%2Fget-fund#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/get-fund", "fund_id": "a3hSk000000N8sxIAC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/get-fund', {'fund_id': 'a3hSk000000N8sxIAC'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("fca-register/get-fund", {
  "fund_id": "a3hSk000000N8sxIAC"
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
	result, err := c.Run(ctx, "fca-register/get-fund", sandbase.Params{
		"fund_id": "a3hSk000000N8sxIAC",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/fca-register/get-fund` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A register fund URL, https://register.fca.org.uk/s/product?id=...  |
| `fund_id` | string |  | Register id of the fund (`a3hSk000000N8sxIAC`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$.  |

## Details

The FCA Register Get Fund API retrieves the full regulatory record of a specific fund registered with the Financial Conduct Authority. It provides metadata including the Product Reference Number (PRN), regulatory status, scheme and product types, operators, involved firms, and associated sub-funds. Requests accept either an FCA fund identifier or a direct register product URL.

### Use cases

- Verify the authorization status and legislative framework under which an overseas or domestic fund operates.
- Identify the operational entities associated with a fund, such as its operator, depositary, and UK representative.
- Map the constituent sub-funds belonging to an umbrella fund structure using their PRNs and fund IDs.
- Retrieve contact and physical address details for facilities provided by involved firms in the UK and overseas.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/get-fund" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"fund_id": "a3hSk000000N8sxIAC"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fund_id` | string | No | Register id of the fund (`a3hSk000000N8sxIAC`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$. |
| `url` | string | No | A register fund URL, https://register.fca.org.uk/s/product?id=... |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "effective_date": "2026-07-02",
  "fund_id": "a3hSk000000N8sxIAC",
  "involved_firms": [
    {
      "address": {
        "country": "IRELAND",
        "county": "Dublin 2",
        "email": null,
        "lines": [
          "30 Herbert Street"
        ],
        "phone": null,
        "postcode": "D02 W329",
        "town": null,
        "website": null
      },
      "firm_id": "001b000000MfHK2AAN",
      "frn": "186336",
      "name": "Brown Brothers Harriman Trustee Services (Ireland) Limited",
      "role": "CIS Trustee/Depositary",
      "uk_facilities_address": {
        "country": "UNITED KINGDOM",
        "county": null,
        "email": null,
        "lines": [
          "4th Floor"
        ],
        "phone": null,
        "postcode": "EC4N 8AF",
        "town": "London",
        "website": null
      }
    }
  ],
  "legislative_reference": "Section 271A Recognition of a CIS (Overseas Funds Regime)",
  "long_name": "Vanguard Funds PLC",
  "name": "Vanguard Funds PLC",
  "observed_at_ms": 1797263118952,
  "operator": {
    "firm_id": "001b000000MfHKFAA3",
    "frn": "186393",
    "name": "Vanguard Group (Ireland) Limited",
    "role": "CIS Operator"
  },
  "prn": "1059349",
  "product_type": "SICAV",
  "scheme_type": "Offshore",
  "source_url": "https://register.fca.org.uk/s/product?id=a3hSk000000N8sxIAC",
  "status": "Recognised",
  "status_description": "This is a fund set up in another country that can be marketed to investors in the UK and is available for investment.",
  "status_effective_date": "2026-07-02",
  "sub_fund_count": 53,
  "sub_funds": [
    {
      "fund_id": "a3hSk000000N8tTIAS",
      "name": "Vanguard Active EUR Corporate Bond UCITS ETF",
      "prn": "1059382",
      "product_type": "Other",
      "scheme_type": "Sub-Fund (Off-shore)",
      "source_url": "https://register.fca.org.uk/s/product?id=a3hSk000000N8tTIAS"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `fund_id` | The unique 15-character or 18-character alphanumeric identifier assigned to the fund in the FCA register. |
| `prn` | The Product Reference Number issued to the fund by the FCA, represented as a string. |
| `status` | The current authorization or recognition status of the fund (for example, 'Recognised'). |
| `status_effective_date` | The date when the current regulatory status took effect, formatted as YYYY-MM-DD. |
| `legislative_reference` | The legal rule or statutory section governing the fund's authorization or recognition. |
| `operator.frn` | The Firm Reference Number of the entity acting as the fund's operator. |
| `involved_firms[].role` | The designated function of the affiliated entity, such as 'CIS Trustee/Depositary' or 'CIS UK Representative'. |
| `involved_firms[].uk_facilities_address.postcode` | The postal code for the firm's UK facilities office. |
| `sub_fund_count` | The total number of sub-funds associated with this umbrella fund record. |
| `sub_funds[].fund_id` | The register fund identifier for an individual sub-fund. |

### Notes

- Provide either `fund_id` (matching `^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$`) or a full register product `url` starting with `https://register.fca.org.uk/s/product?id=`.
- Sub-fund IDs returned in the `sub_funds` array can be passed back into this endpoint to inspect individual sub-fund records.
- To look up valid fund identifiers from a name or product reference number, use [fca-register/search-funds](/apis/fca-register/search-funds).
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/get-fund.json`](../../../catalog/models/fca-register/get-fund.json) · Store page: https://www.sandbase.ai/model/fca-register/get-fund
