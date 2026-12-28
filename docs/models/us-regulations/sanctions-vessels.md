# US Regulations Sanctioned Vessels and Aircraft API: pricing, parameters and code examples

`us-regulations/sanctions-vessels` · data API · US Regulations · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-regulations.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=us-regulations%2Fsanctions-vessels#inspect)

**Price:** $0.002501 per run in this example (actual price may vary) · **Modes:** sync

List and search OFAC-sanctioned vessels and aircraft by name, flag country, call sign, or sanctions program.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002501 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002501)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fsanctions-vessels#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=us-regulations%2Fsanctions-vessels#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "us-regulations/sanctions-vessels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('us-regulations/sanctions-vessels', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("us-regulations/sanctions-vessels", {});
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
	result, err := c.Run(ctx, "us-regulations/sanctions-vessels", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/us-regulations/sanctions-vessels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `flag` | string |  | Only vessels under this flag, as an English country name such as Cuba, Iran or Panama.  |
| `keyword` | string |  | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions.  |
| `program` | string |  | One sanctions program by its code, such as CUBA, IRAN or CYBER2, the program on sanctions_programs rows.  |
| `asset_type` | string |  | Which kind: all (the default), vessel or aircraft.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint provides records of vessels and aircraft listed on OFAC sanctions lists verbatim as released by the agency. Users can filter entries by asset type, flag country, sanctions program code, or keyword. Results return in batches of 20 records per call.

### Use cases

- Screen maritime vessels against OFAC sanctions using IMO numbers or vessel names.
- Verify aircraft registrations and call signs prior to charter agreements.
- Filter blocked transport assets associated with specific sanctions programs like CUBA or IRAN.
- Review vessel flag jurisdictions during maritime transport compliance checks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/us-regulations/sanctions-vessels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asset_type` | string | No | Which kind: all (the default), vessel or aircraft. |
| `flag` | string | No | Only vessels under this flag, as an English country name such as Cuba, Iran or Panama. |
| `keyword` | string | No | English search words, up to 100 characters: tariff for documents, cosmetic labeling for CFR sections, an agency name for agencies, or a name, alias or IMO number for the sanctions actions. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `program` | string | No | One sanctions program by its code, such as CUBA, IRAN or CYBER2, the program on sanctions_programs rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "sanctions_vessels",
  "count": 20,
  "next_page_token": "pt1.V8rxJb4LY10F06XS_Q1uupIW-H2V6OjiDGRTu53lQSK8-4XgdVGNaAwz_TzoxUj3XrhG4UcTglFpXUw9cAzDK5uO0t2KPLK-Xwy99R3rC-mfD54h2e77IcFTFIs8hTCZEhXa6zSbSGgnNho3zpUsGJxaN...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "us_regulations",
  "results": [
    {
      "attribution": "Official sanctions list data from U.S. Treasury OFAC (https://sanctionslistservice.ofac.treas.gov). Returned verbatim; this API does not perform identity mat...",
      "call_sign": "CL2192",
      "entity_id": "4238",
      "entity_type": "vessel",
      "license": "US-Public-Domain",
      "list_type": "sdn",
      "list_updated_at": "2026-12-18",
      "name": "MAR AZUL",
      "platform": "us_regulations",
      "program": "CUBA",
      "programs": [
        "CUBA"
      ],
      "rank": 1,
      "source": "ofac",
      "total_count": 1899,
      "vessel_flag": "Cuba",
      "vessel_owner": "Samir de Navegacion S.A.",
      "vessel_type": "Tug"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of records returned in the current page. |
| `next_page_token` | The pagination token to supply in page_token on the subsequent call to retrieve the next page. |
| `pagination.has_more` | A boolean indicating whether additional records exist beyond the current page. |
| `results[].entity_id` | The unique OFAC identification number for the sanctioned asset. |
| `results[].name` | The primary registered name of the vessel or aircraft. |
| `results[].call_sign` | The radio call sign assigned to the vessel or aircraft. |
| `results[].program` | The primary sanctions program code under which the asset is listed. |
| `results[].vessel_flag` | The country flag under which the vessel is registered. |
| `results[].vessel_owner` | The registered owner of the vessel. |
| `results[].remarks` | Supplementary identification details such as IMO numbers and former vessel names. |

### Notes

- Each page returns up to 20 records; pass next_page_token into page_token with unchanged parameters to retrieve the next page.
- Filter by asset_type using vessel, aircraft, or all.
- The keyword field accepts English search terms, aliases, or IMO numbers up to 100 characters.
- The final page of results omits the next_page_token field.

### Pricing

$0.002501 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/us-regulations/sanctions-vessels.json`](../../../catalog/models/us-regulations/sanctions-vessels.json) · Store page: https://www.sandbase.ai/model/us-regulations/sanctions-vessels
