# Company Registry Business Register Codes API: pricing, parameters and code examples

`company-registry/registration-authorities` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fregistration-authorities#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List global business registries and their authority codes, or look up details for a specific registration authority.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fregistration-authorities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fregistration-authorities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/registration-authorities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/registration-authorities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/registration-authorities", {});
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
	result, err := c.Run(ctx, "company-registry/registration-authorities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/company-registry/registration-authorities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string |  | One code to look up: a 4-character legal form code such as H1UM in legal_forms, or a register code such as RA000598 in registration_authorities. Left out, the whole list is paged.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This API returns international business registries alongside their identification codes, managing organizations, jurisdictions, and official websites. Users can retrieve the complete list fifty records at a time or query a single register code directly. Pagination requires supplying the token returned by the previous call.

### Use cases

- Map registration authority codes to their respective government business registers.
- Validate business registry codes referenced in corporate identity records.
- Locate official corporate registry portals across different national jurisdictions.
- Maintain an internal catalog of international company registration agencies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/registration-authorities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | No | One code to look up: a 4-character legal form code such as H1UM in legal_forms, or a register code such as RA000598 in registration_authorities. Left out, the whole list is paged. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "registration_authorities",
  "count": 50,
  "next_page_token": "pt1.TAnrVkjM72I3NTd4hi1m0JVDUPKfv1haZSdCVnjRg4TKkIHkADCpCIjrb_2McmSsHrZt4v2vjrMrjOh6gs2JHpluVvzjGZWGGPnEWenTCPeWYq4jd7XtWNFmWlbWdN2Ywy4wfXTWQZh6UVDH4HECj67rz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "company_registry",
  "results": [
    {
      "code": "RA000001",
      "collected_at": "2026-12-27T14:48:18+00:00",
      "countries": [
        "AF"
      ],
      "license": "CC0 1.0",
      "name": "Afghanistan Central Business Registry (Ministry of Commerce and Industries)",
      "organization_name": "Afghanistan Central Business Registry (Ministry of Commerce and Industries)",
      "platform": "company_registry",
      "rank": 1,
      "source_registry": "GLEIF Global LEI Index",
      "total_count": 1138,
      "url": "https://api.gleif.org/api/v1/registration-authorities/RA000001",
      "website": "http://www.acbr.gov.af/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].code` | Unique identification code assigned to the registration authority. |
| `results[].name` | Standard name of the business register. |
| `results[].organization_name` | Name of the entity or ministry responsible for operating the registry. |
| `results[].countries[]` | Two-letter country code for the jurisdiction covered by the register. |
| `results[].website` | Public website address of the business register. |
| `results[].source_registry` | Name of the source index providing the register details. |
| `results[].license` | Open-data terms governing the reuse of the record. |
| `next_page_token` | Token string used in page_token to fetch the following set of results. |

### Notes

- Set code to an individual register identifier such as RA000598 to view a single authority, or leave it blank to browse all entries.
- Responses contain up to 50 records per page.
- Omit page_token on the first call, then pass next_page_token as page_token on subsequent calls until next_page_token is absent.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/registration-authorities.json`](../../../catalog/models/company-registry/registration-authorities.json) · Store page: https://www.sandbase.ai/model/company-registry/registration-authorities
