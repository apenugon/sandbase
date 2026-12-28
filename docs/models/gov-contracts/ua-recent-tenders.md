# Government Contracts Recent Ukraine Tenders API: pricing, parameters and code examples

`gov-contracts/ua-recent-tenders` · data API · Government Contracts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/government-contracts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=gov-contracts%2Fua-recent-tenders#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List recently modified public procurement tenders from Ukraine with an optional row count limit.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.0045 |
| limit=50 | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fua-recent-tenders#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=gov-contracts%2Fua-recent-tenders#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gov-contracts/ua-recent-tenders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('gov-contracts/ua-recent-tenders', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("gov-contracts/ua-recent-tenders", {});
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
	result, err := c.Run(ctx, "gov-contracts/ua-recent-tenders", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/gov-contracts/ua-recent-tenders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. default `50`; range 1–50 |

## Details

This endpoint retrieves recently modified public procurement tenders from Ukraine. It returns tender identifiers, modification timestamps, and direct source links. An optional limit parameter controls the number of records returned in a single request.

### Use cases

- Track newly modified Ukrainian public procurement tenders in near real time.
- Identify tender identifiers to fetch detailed procurement records using subsequent endpoints.
- Monitor recent bidding activity across municipal and national government entities.
- Sync external procurement databases with recent tender modifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/gov-contracts/ua-recent-tenders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "ua_recent_tenders",
  "count": 50,
  "platform": "gov_contracts",
  "results": [
    {
      "attribution": "Ukraine Prozorro Public Procurement API (https://public-api.prozorro.gov.ua, https://prozorro.gov.ua), licensed under CC BY 4.0.",
      "collected_at": "2026-12-27T14:52:20+00:00",
      "internal_id": "c17d097cbaa848fb86cf8ed7e46a3612",
      "license": "CC-BY-4.0",
      "platform": "gov_contracts",
      "rank": 1,
      "source": "ua_prozorro",
      "tender_api_url": "https://public-api.prozorro.gov.ua/api/2.5/tenders/c17d097cbaa848fb86cf8ed7e46a3612",
      "updated_at": "2026-12-27T16:51:37+02:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of tender records returned in the current response. |
| `results[].internal_id` | Unique identifier for the tender, used to query detailed tender information. |
| `results[].rank` | Order index of the record based on how recently it changed, starting at 1. |
| `results[].updated_at` | Timestamp indicating when the tender was most recently modified in the source system. |
| `results[].collected_at` | Timestamp recording when this tender entry was retrieved. |
| `results[].tender_api_url` | Direct URL pointing to the raw tender resource on the origin system. |
| `results[].attribution` | Attribution and licensing notice required for reuse of the procurement data. |

### Notes

- The limit parameter accepts an integer between 1 and 50, defaulting to 50.
- Records sort in descending order of modification time, with rank 1 representing the latest change.
- Pass results[].internal_id to the ua_tender_detail endpoint to access full tender documentation.

### Pricing

$0.0045 per block of 50 rows: the default 50 rows cost $0.0045, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/gov-contracts/ua-recent-tenders.json`](../../../catalog/models/gov-contracts/ua-recent-tenders.json) · Store page: https://www.sandbase.ai/model/gov-contracts/ua-recent-tenders
