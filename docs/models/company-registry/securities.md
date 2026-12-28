# Company Registry ISIN and LEI Securities API: pricing, parameters and code examples

`company-registry/securities` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fsecurities#inspect)

**Price:** $0.024 per run in this example (actual price may vary) · **Modes:** sync

List International Securities Identification Numbers linked to a Legal Entity Identifier, or look up the entity behind a specific security identifier. Pass either a 20-character LEI or a 12-character ISIN.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.024 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.024)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fsecurities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fsecurities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/securities", "lei": "HWUPKR0MPOU8FGXBT394"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/securities', {'lei': 'HWUPKR0MPOU8FGXBT394'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/securities", {
  "lei": "HWUPKR0MPOU8FGXBT394"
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
	result, err := c.Run(ctx, "company-registry/securities", sandbase.Params{
		"lei": "HWUPKR0MPOU8FGXBT394",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/securities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lei` | string |  | A 20-character LEI such as HWUPKR0MPOU8FGXBT394, from search or lei_lookup rows. In securities, pass either lei or isin.  |
| `isin` | string |  | A 12-character ISIN such as US0378331005, to find its issuer. Pass either lei or isin.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns securities identifiers associated with registered legal entities. Users supply either a 20-character LEI to review all associated securities, or a 12-character ISIN to find the issuing entity. Responses include entity identifiers, registry attribution, and licensing terms.

### Use cases

- Map financial instrument identifiers to parent corporate entities for regulatory reporting.
- Retrieve all outstanding securities issued under a specific Legal Entity Identifier.
- Verify the corporate issuer responsible for a specific security code.
- Standardize asset master data by linking ISIN records to global company identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/securities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lei": "HWUPKR0MPOU8FGXBT394"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `isin` | string | No | A 12-character ISIN such as US0378331005, to find its issuer. Pass either lei or isin. |
| `lei` | string | No | A 20-character LEI such as HWUPKR0MPOU8FGXBT394, from search or lei_lookup rows. In securities, pass either lei or isin. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "securities",
  "count": 20,
  "next_page_token": "pt1.v80e0CtRvM_qLc3fSRXVLgYeslwfWyczZcG-YDwwJpaQ9Z_5who4yBwFgpFTM5Kg_2qSUtB3WUUO746kldWCqxOEOO20VXy4_1RhJKpPh0u0REsU_LT22KYasA9UbAFrNGZ4Y5JGHfMCfKuuhJM70adMn...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "collected_at": "2026-12-27T14:48:15+00:00",
      "isin": "US03785CR425",
      "lei": "HWUPKR0MPOU8FGXBT394",
      "license": "CC0 1.0",
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "GLEIF Global LEI Index",
      "total_count": 956,
      "url": "https://search.gleif.org/#/record/HWUPKR0MPOU8FGXBT394"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of security records returned in the current response page. |
| `next_page_token` | The token used to fetch the subsequent page of results, or absent on the last page. |
| `pagination.has_more` | Indicates whether additional pages of results remain. |
| `results[].isin` | The 12-character International Securities Identification Number. |
| `results[].lei` | The 20-character Legal Entity Identifier of the issuing company. |
| `results[].source_registry` | The originating database or register providing the mapping. |
| `results[].license` | The open-data licensing terms applicable to the record. |
| `results[].total_count` | The total number of security records linked to the identifier across all pages. |

### Notes

- Supply exactly one primary identifier: either a 12-character ISIN or a 20-character LEI.
- Responses return up to 20 records per page.
- To access subsequent pages, provide the next_page_token value as page_token while keeping other parameters unchanged.
- The final page omits next_page_token, indicating no further results remain.

### Pricing

$0.024 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/securities.json`](../../../catalog/models/company-registry/securities.json) · Store page: https://www.sandbase.ai/model/company-registry/securities
