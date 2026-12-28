# Government Contracts Ukraine Tender Details API: pricing, parameters and code examples

`gov-contracts/ua-tender-detail` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fua-tender-detail#inspect)

**Price:** $0.002396 per run in this example (actual price may vary) · **Modes:** sync

Look up detailed procurement information for a single Ukrainian Prozorro tender by its 32-character internal identifier. Returns contract values, buyer details, procurement methods, status, and item counts.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002396 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002396)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fua-tender-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fua-tender-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/ua-tender-detail", "internal_id": "d1df23905cac45248db83f82f94906f6"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/ua-tender-detail', {'internal_id': 'd1df23905cac45248db83f82f94906f6'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/ua-tender-detail", {
  "internal_id": "d1df23905cac45248db83f82f94906f6"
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
	result, err := c.Run(ctx, "gov-contracts/ua-tender-detail", sandbase.Params{
		"internal_id": "d1df23905cac45248db83f82f94906f6",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/ua-tender-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `internal_id` | string | yes | Prozorro's 32-character identifier, such as d1df23905cac45248db83f82f94906f6, the internal_id on ua_recent_tenders rows, or its public-api.prozorro.gov.ua link. Notice numbers starting with UA- do not work. A tender…  |

## Details

This endpoint retrieves procurement details for a specific tender in Ukraine's Prozorro system. It requires the 32-character internal tender ID rather than standard public notice numbers. The response includes buyer names, contract values, procurement categories, and award counts.

### Use cases

- Monitor the completion status and total value of a tracked public procurement process.
- Extract buyer names and procurement procedures for municipal compliance auditing.
- Analyze item counts and award quantities across specific public procurement records.
- Resolve official tender notice numbers and portal URLs from internal system IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/ua-tender-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"internal_id": "d1df23905cac45248db83f82f94906f6"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `internal_id` | string | Yes | Prozorro's 32-character identifier, such as d1df23905cac45248db83f82f94906f6, the internal_id on ua_recent_tenders rows, or its public-api.prozorro.gov.ua link. Notice numbers starting with UA- do not work. A tender that does not exist returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ua_tender_detail",
  "platform": "gov_contracts",
  "results": {
    "attribution": "Ukraine Prozorro Public Procurement API (https://public-api.prozorro.gov.ua, https://prozorro.gov.ua), licensed under CC BY 4.0.",
    "award_count": 1,
    "buyer_name": "Брусницька сільська рада",
    "currency": "UAH",
    "internal_id": "d1df23905cac45248db83f82f94906f6",
    "is_vat_included": false,
    "item_count": 1,
    "license": "CC-BY-4.0",
    "platform": "gov_contracts",
    "procurement_method": "limited",
    "procurement_method_type": "reporting",
    "source": "ua_prozorro",
    "status": "complete",
    "tender_id": "UA-2026-12-23-024247-a",
    "title": "Послуги з гарантійного (сервісного) супроводу роботи сонячної електростанції та системи накопичення електричної енергії в Опорному закладі «Брусницький ЗЗСО ...",
    "updated_at": "2026-12-23T21:09:53+02:00",
    "url": "https://prozorro.gov.ua/tender/UA-2026-12-23-024247-a",
    "value_amount": 181000
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.tender_id` | The public tender notice identifier starting with UA. |
| `results.title` | The title describing the procured goods, works, or services. |
| `results.buyer_name` | The name of the government or municipal entity procuring the contract. |
| `results.status` | The current procedural state of the tender, such as complete. |
| `results.value_amount` | The total monetary value of the tender. |
| `results.currency` | The currency code associated with the tender value. |
| `results.is_vat_included` | Indicates whether value-added tax is included in the stated amount. |
| `results.procurement_method` | The legal procurement mechanism used for the tender. |
| `results.award_count` | The total number of contract awards issued for the tender. |

### Notes

- Requests require the 32-character hexadecimal internal identifier; notice numbers beginning with UA- do not work.
- Queries for tender IDs that do not exist return an empty result.
- The data includes attribution metadata governed by the CC BY 4.0 license.

### Pricing

$0.002396 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/ua-tender-detail.json`](../../../catalog/models/gov-contracts/ua-tender-detail.json) · Store page: https://www.sandbase.ai/model/gov-contracts/ua-tender-detail
