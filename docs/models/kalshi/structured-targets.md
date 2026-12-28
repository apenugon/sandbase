# Kalshi Market Entities and Names API: pricing, parameters and code examples

`kalshi/structured-targets` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fstructured-targets#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List teams, players, performers, companies, and other named entities tied to Kalshi prediction markets, with optional filters by competition or category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fstructured-targets#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fstructured-targets#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/structured-targets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/structured-targets', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/structured-targets", {});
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
	result, err := c.Run(ctx, "kalshi/structured-targets", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/structured-targets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Keep one kind, such as football_team, basketball_player, film or company.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `competition` | string |  | Keep one competition, exactly as Kalshi writes it, such as NFL or NBA.  |

## Details

This endpoint returns named subjects associated with Kalshi markets, including athletes, teams, actors, and corporations. Requests can filter results by specific competition or entity type. Each page yields up to 20 records alongside category-specific details.

### Use cases

- Retrieve player identifiers and team affiliations for sports prediction markets.
- Map actors and films to entertainment-related event contracts.
- Filter active sports competitors to check market coverage for leagues like the NFL or NBA.
- Resolve entity names to persistent unique identifiers across markets.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/structured-targets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `competition` | string | No | Keep one competition, exactly as Kalshi writes it, such as NFL or NBA. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `type` | string | No | Keep one kind, such as football_team, basketball_player, film or company. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "structured_targets",
  "count": 20,
  "next_page_token": "pt1.rzBzJC-T91-2V_csDdDn2z4iis0MecNjd_gNq4Rb1FyINbKr841aoR4pQ5iMwEqOKk9f4gQEp2oytatGiNRM0yZDVeK9KVlsNz04dNrjqejKtnTNYI8CH78LMJo1sKyDFhZe-TzRSPJBy3HYuzbwN5oQS...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kalshi",
  "results": [
    {
      "details": {
        "films": [
          "03ee45a9-5333-4f34-b9f1-8dc6d3689b14"
        ],
        "first_name": "Cdr",
        "last_name": "Higgins"
      },
      "id": "00002c26-3545-4432-afc5-01b11db2cbde",
      "name": "Cdr Higgins",
      "platform": "kalshi",
      "rank": 1,
      "type": "actor",
      "updated_at": "2026-03-27T19:19:46+00:00"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of entity records returned in the current response page. |
| `next_page_token` | Pagination cursor to provide in page_token for the subsequent page of results. |
| `pagination.has_more` | Indicates whether additional pages of entities remain. |
| `results[].id` | Unique identifier assigned to the entity. |
| `results[].name` | Display name of the team, athlete, company, or performer. |
| `results[].type` | Classification of the entity, such as actor, basketball_player, or football_player. |
| `results[].details` | Key-value attributes specific to the entity type, such as position, jersey number, or associated films. |
| `results[].updated_at` | Timestamp indicating when the entity record was most recently modified. |

### Notes

- Responses return a maximum of 20 records per page.
- To paginate, provide next_page_token as the page_token parameter on the following call without changing other parameters.
- The keys present within the details object change based on the entity type.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/structured-targets.json`](../../../catalog/models/kalshi/structured-targets.json) · Store page: https://www.sandbase.ai/model/kalshi/structured-targets
