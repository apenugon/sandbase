# Crypto Market Token Generation Event Status API: pricing, parameters and code examples

`crypto-market/tge-status` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ftge-status#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

Look up token generation event status and trading venues for a cryptocurrency project using a name or symbol keyword.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftge-status#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ftge-status#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/tge-status", "keyword": "monad"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/tge-status', {'keyword': 'monad'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/tge-status", {
  "keyword": "monad"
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
	result, err := c.Run(ctx, "crypto-market/tge-status", sandbase.Params{
		"keyword": "monad",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/tge-status` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 1. The default applies when you leave it out, and a call can return fewer rows. Larger values return 422.  |
| `keyword` | string | yes | Project name or token symbol for tge_status, such as monad or bitcoin.  |

## Details

This endpoint returns the launch status and associated exchange listings for a specified cryptocurrency project. Users supply a project name or token symbol as a keyword search. Unlaunched tokens only appear if they are scheduled among the next 50 upcoming token generation events.

### Use cases

- Check whether a project has concluded its token generation event or remains in pre-launch status.
- Identify active centralized and decentralized exchanges trading a specific token.
- Monitor upcoming token launches that rank within the next 50 scheduled generation events.
- Track status transitions from pre-launch to post-launch across target project watchlists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/tge-status" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "monad"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Project name or token symbol for tge_status, such as monad or bitcoin. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 1. The default applies when you leave it out, and a call can return fewer rows. Larger values return 422. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tge_status",
  "count": 1,
  "platform": "crypto_market",
  "results": [
    {
      "exchanges": [
        "LBANK"
      ],
      "last_event_at": null,
      "platform": "crypto_market",
      "project_name": "Monad",
      "status": "post"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the endpoint. |
| `count` | The total number of result records returned in the response. |
| `platform` | The data source platform identifier for the query. |
| `results[]` | A list containing the project details and event status. |
| `results[].exchanges[]` | A trading venue listing the token, including centralized and decentralized exchanges. |
| `results[].last_event_at` | The timestamp of the most recent token generation event, or null if not available. |
| `results[].platform` | The data platform code associated with the project record. |
| `results[].project_name` | The display name of the cryptocurrency project. |
| `results[].status` | The launch state of the token, such as pre for upcoming or post for completed events. |

### Notes

- The limit parameter only accepts the integer 1; values above 1 trigger a 422 error code.
- A token that has not launched returns empty results unless it is included in the next 50 scheduled launches.
- The exchanges list reports up to 20 trading venues across centralized and decentralized platforms.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/tge-status.json`](../../../catalog/models/crypto-market/tge-status.json) · Store page: https://www.sandbase.ai/model/crypto-market/tge-status
