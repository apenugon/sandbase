# Government Contracts Chile Tender Details API: pricing, parameters and code examples

`gov-contracts/cl-tender-detail` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fcl-tender-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive metadata for a single Chilean public procurement tender using its tender identifier, OCID, or official link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fcl-tender-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fcl-tender-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/cl-tender-detail", "tender_id": "2273-65-L126"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/cl-tender-detail', {'tender_id': '2273-65-L126'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/cl-tender-detail", {
  "tender_id": "2273-65-L126"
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
	result, err := c.Run(ctx, "gov-contracts/cl-tender-detail", sandbase.Params{
		"tender_id": "2273-65-L126",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/cl-tender-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tender_id` | string | yes | Chilean tender number such as 2273-65-L126, the tender_id on cl_tenders rows. Its OCID or an official link with the number works too. A tender that does not exist returns an empty result.  |

## Details

This API returns information on a specific Chilean public procurement tender, including buyer identification, submission deadlines, procedure types, and estimated monetary values. It requires a single tender identifier, such as a Mercado Publico code, OCID, or official link.

### Use cases

- Track bidding deadlines and submission requirements for Chilean municipal contracts.
- Inspect estimated contract values and procurement methods for specific government opportunities.
- Verify buyer names and administrative departments issuing public tenders.
- Monitor the active status and scope of work for specific procurement notices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/cl-tender-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tender_id": "2273-65-L126"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tender_id` | string | Yes | Chilean tender number such as 2273-65-L126, the tender_id on cl_tenders rows. Its OCID or an official link with the number works too. A tender that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cl_tender_detail",
  "platform": "gov_contracts",
  "results": {
    "attribution": "ChileCompra Mercado Publico OCDS API (https://api.mercadopublico.cl). Official public procurement open data.",
    "buyer_name": "I MUNICIPALIDAD DE LA PINTANA | DEPARTAMENTO ADQUISICIONES MUNICIPAL",
    "currency": "CLP",
    "deadline_at": "2026-11-09T16:00:00+00:00",
    "description": "INTERNET CABAÑAS EL TABO. Lugar de prestación del servicio: El servicio deberá ser instalado y prestado en el inmueble ubicado en calle Las Gaviotas N° 360, ...",
    "item_count": 1,
    "license": "CL-Open-Data-OCDS",
    "ocid": "ocds-70d2nz-2273-65-L126",
    "platform": "gov_contracts",
    "procurement_method": "Licitación Pública Menor a 100 UTM (L1)",
    "published_at": "2026-11-02T13:57:55+00:00",
    "source": "cl_chilecompra",
    "status": "active",
    "tender_id": "2273-65-L126",
    "tender_start_at": "2026-11-02T13:57:55+00:00",
    "title": "INTERNET CABAÑAS, EXP  19440 M-4",
    "value_amount": 970000
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.tender_id` | Official identification code assigned to the tender. |
| `results.ocid` | Open Contracting Data Standard globally unique identifier. |
| `results.title` | Official title or subject line of the procurement process. |
| `results.description` | Full text details regarding the requested goods, services, or locations. |
| `results.buyer_name` | Name of the government entity or municipal department acquiring the service. |
| `results.procurement_method` | Legal bidding procedure category under Chilean procurement rules. |
| `results.status` | Current operational state of the tender process. |
| `results.deadline_at` | ISO 8601 timestamp for the bid submission cutoff time. |
| `results.value_amount` | Estimated total budget or monetary amount allocated for the contract. |
| `results.currency` | Currency code corresponding to the estimated contract amount. |

### Notes

- Accepts standard tender numbers like 2273-65-L126, OCID strings, or official webpage links containing the identifier.
- Supplying an identifier that does not exist results in an empty result set.
- Values are typically denominated in Chilean pesos (CLP).

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/cl-tender-detail.json`](../../../catalog/models/gov-contracts/cl-tender-detail.json) · Store page: https://www.sandbase.ai/model/gov-contracts/cl-tender-detail
