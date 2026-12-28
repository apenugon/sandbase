# Company Registry LEI Issuers API: pricing, parameters and code examples

`company-registry/lei-issuers` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Flei-issuers#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List accredited Legal Entity Identifier (LEI) issuers along with their identification codes, accreditation dates, and official portals. Requests accept an optional pagination token to browse through multiple pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Flei-issuers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Flei-issuers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/lei-issuers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/lei-issuers', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/lei-issuers", {});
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
	result, err := c.Run(ctx, "company-registry/lei-issuers", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/lei-issuers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns organizations accredited to issue Legal Entity Identifiers, also referred to as Local Operating Units. It supplies each issuer's LEI, legal name, trading name, accreditation timestamp, and website. The initial call requires no parameters, while subsequent pages accept a page token.

### Use cases

- Map managing Local Operating Unit codes to their respective accredited issuing bodies.
- Verify accreditation status and registration dates for institutional LEI providers.
- Direct entities to official issuer websites for identifier application portals.
- Maintain a reference directory of recognized global registration authorities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/lei-issuers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "lei_issuers",
  "count": 42,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "company_registry",
  "results": [
    {
      "accredited_at": "2018-01-30T00:00:00+00:00",
      "collected_at": "2026-12-27T14:48:20+00:00",
      "lei": "029200067A7K6CH0H586",
      "license": "CC0 1.0",
      "marketing_name": "Central Securities Clearing System plc of Nigeria",
      "name": "Central Securities Clearing System PLC",
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "GLEIF Global LEI Index",
      "total_count": 42,
      "url": "https://search.gleif.org/#/record/029200067A7K6CH0H586",
      "website": "https://lei.cscs.ng/cscslei/cscs-lei.php"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of issuer records included in the current response. |
| `next_page_token` | Opaque string token for retrieving the next page of records, or null if on the last page. |
| `results[].lei` | Twenty-character Legal Entity Identifier code of the accredited issuer. |
| `results[].name` | Official registered legal name of the issuing organization. |
| `results[].marketing_name` | Public or commercial brand name used by the issuer. |
| `results[].accredited_at` | ISO 8601 timestamp marking when the organization received LEI accreditation. |
| `results[].source_registry` | Name of the source registry supplying the record data. |
| `results[].website` | Official web address for the issuer's LEI services. |

### Notes

- Leave page_token empty for the first request, then pass the returned next_page_token to fetch following pages.
- The next_page_token field returns null when the end of the listing is reached.
- Each record includes the originating repository under source_registry and terms of use under license.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/lei-issuers.json`](../../../catalog/models/company-registry/lei-issuers.json) · Store page: https://www.sandbase.ai/model/company-registry/lei-issuers
