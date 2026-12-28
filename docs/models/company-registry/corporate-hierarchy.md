# Company Registry Parents and Subsidiaries API: pricing, parameters and code examples

`company-registry/corporate-hierarchy` · data API · Company Registry · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/company-registry.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=company-registry%2Fcorporate-hierarchy#inspect)

**Price:** $0.048 per run in this example (actual price may vary) · **Modes:** sync

List direct or ultimate parent companies or subsidiaries for an organization using its 20-character Legal Entity Identifier (LEI).

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.048 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcorporate-hierarchy#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=company-registry%2Fcorporate-hierarchy#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "company-registry/corporate-hierarchy", "lei": "HWUPKR0MPOU8FGXBT394"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('company-registry/corporate-hierarchy', {'lei': 'HWUPKR0MPOU8FGXBT394'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("company-registry/corporate-hierarchy", {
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
	result, err := c.Run(ctx, "company-registry/corporate-hierarchy", sandbase.Params{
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

Same call via the path form: `POST /v1/api/company-registry/corporate-hierarchy` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lei` | string | yes | A 20-character LEI such as HWUPKR0MPOU8FGXBT394, from search or lei_lookup rows. In securities, pass either lei or isin.  |
| `relation` | string |  | Which relatives to list: direct_children (the default), ultimate_children, direct_parent or ultimate_parent.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns corporate hierarchy records for a specified business entity. Callers supply a 20-character LEI and specify whether to retrieve direct or ultimate parents or children. Entities that have not reported parent or subsidiary links return an empty list.

### Use cases

- Map all direct operating subsidiaries under a corporate holding company.
- Identify the ultimate parent entity of a counterparty during vendor risk assessments.
- Group subsidiary entities by jurisdiction to evaluate regional legal exposure.
- Trace cross-border ownership structures using consolidated accounting links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/company-registry/corporate-hierarchy" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lei": "HWUPKR0MPOU8FGXBT394"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `lei` | string | Yes | A 20-character LEI such as HWUPKR0MPOU8FGXBT394, from search or lei_lookup rows. In securities, pass either lei or isin. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. French officers come in one call and do not take it. |
| `relation` | string | No | Which relatives to list: direct_children (the default), ultimate_children, direct_parent or ultimate_parent. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "corporate_hierarchy",
  "count": 8,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "company_registry",
  "results": [
    {
      "address": "Ground Floor of Tower B, PrimeCo Union City, Plot Nos. 18, 19A And 19B, Sy No. 76 & 87, Sadarmangala Industrial Area, Krishnarajapuram Hobli, Kadugodi, Banga...",
      "collected_at": "2026-12-27T14:48:13+00:00",
      "country": "IN",
      "jurisdiction": "IN",
      "legal_form": "YSP9",
      "lei": "2549008YU9EOMHFUA249",
      "license": "CC0 1.0",
      "name": "APPLE OPERATIONS INDIA PRIVATE LIMITED",
      "platform": "company_registry",
      "rank": 1,
      "registration_id": "U72100KA2023PTC173466",
      "relation": "direct_children",
      "source_lei": "HWUPKR0MPOU8FGXBT394",
      "source_registry": "GLEIF Global LEI Index",
      "status": "active",
      "total_count": 8,
      "url": "https://search.gleif.org/#/record/2549008YU9EOMHFUA249"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].name` | Legal business name of the related entity. |
| `results[].lei` | 20-character Legal Entity Identifier of the related entity. |
| `results[].relation` | Type of relationship relative to the queried LEI, such as direct children. |
| `results[].jurisdiction` | Jurisdiction or regional code where the related entity is legally incorporated. |
| `results[].registration_id` | Local business registration identifier assigned to the entity. |
| `results[].status` | Operating status of the related entity, such as active. |
| `results[].source_registry` | Official index or registry providing the entity record. |
| `next_page_token` | Cursor token for retrieving the subsequent page of results, or null when finished. |

### Notes

- Requires a valid 20-character LEI string.
- The relation parameter accepts direct_children, ultimate_children, direct_parent, or ultimate_parent.
- Results return up to 20 entities per page; pass next_page_token as page_token to fetch subsequent pages.
- If an entity has not reported hierarchical relationships, the results array is empty.

### Pricing

$0.048 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/company-registry/corporate-hierarchy.json`](../../../catalog/models/company-registry/corporate-hierarchy.json) · Store page: https://www.sandbase.ai/model/company-registry/corporate-hierarchy
