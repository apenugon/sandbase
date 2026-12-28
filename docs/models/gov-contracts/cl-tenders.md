# Government Contracts Chile Tender Numbers API: pricing, parameters and code examples

`gov-contracts/cl-tenders` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fcl-tenders#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List public tender identifiers and official reference URLs for Chilean government procurement by month and year.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fcl-tenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fcl-tenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/cl-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/cl-tenders', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/cl-tenders", {});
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
	result, err := c.Run(ctx, "gov-contracts/cl-tenders", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/cl-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | integer |  | Year of the tenders, from 2010 on; pass it together with month. Without both you get last month.  |
| `month` | integer |  | Month of the tenders, 1 to 12; pass it together with year.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns identifiers and official links for Chilean public procurement tenders for a designated month and year dating back to 2010. If both month and year are omitted, it returns records for the previous month. Each item provides a tender ID that can be passed to detail endpoints to access titles, buyers, and values.

### Use cases

- Collect monthly tender identifiers to track public procurement activity in Chile.
- Enumerate tender IDs across historical months for data ingestion and subsequent detail queries.
- Verify official Open Contracting Data Standard identifiers against government procurement records.
- Index award and tender resource links for compliance monitoring and procurement auditing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/cl-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `month` | integer | No | Month of the tenders, 1 to 12; pass it together with year. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `year` | integer | No | Year of the tenders, from 2010 on; pass it together with month. Without both you get last month. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cl_tenders",
  "count": 50,
  "next_page_token": "pt1.aFbIQiwans2IkpDJ-U9Egg3YI4sakfaLMA4ubh1ny7bdqeXRcY5UAjAfbHotKGnnTxhqjfhUYY5u9pzM4WkYV1EbAOZTF34d1VgD_JT4-oQyMhgH7u3lcHGFHpAGc0SUeHCCS3zTFAEZfBJ-31Yn3uIW6...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "ChileCompra Mercado Publico OCDS API (https://api.mercadopublico.cl). Official public procurement open data.",
      "award_api_url": "https://api.mercadopublico.cl/APISOCDS/OCDS/award/2273-65-L126",
      "collected_at": "2026-12-27T14:52:15+00:00",
      "license": "CL-Open-Data-OCDS",
      "ocid": "ocds-70d2nz-2273-65-L126",
      "platform": "gov_contracts",
      "rank": 1,
      "source": "cl_chilecompra",
      "tender_api_url": "https://api.mercadopublico.cl/APISOCDS/OCDS/tender/2273-65-L126",
      "tender_id": "2273-65-L126",
      "total_count": 10001
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].tender_id` | The official identifier for the procurement tender. |
| `results[].ocid` | The Open Contracting Data Standard identifier for the contracting process. |
| `results[].tender_api_url` | The official URL for the tender record. |
| `results[].award_api_url` | The official URL for the contract award record. |
| `results[].rank` | The sequential rank of the tender within the queried month. |
| `results[].collected_at` | The timestamp when the tender record was recorded. |
| `next_page_token` | The token required to request the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |

### Notes

- Provide both year and month together; omitting both defaults to the previous calendar month.
- Each page returns up to 50 tender records.
- To retrieve the next page, pass next_page_token into page_token while keeping other parameters unchanged.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/cl-tenders.json`](../../../catalog/models/gov-contracts/cl-tenders.json) · Store page: https://www.sandbase.ai/model/gov-contracts/cl-tenders
