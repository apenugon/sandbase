# Crypto Market Recent Fundraising Rounds API: pricing, parameters and code examples

`crypto-market/fundraising-rounds` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Ffundraising-rounds#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List recent cryptocurrency project fundraising rounds with stage labels, amounts raised, participating investors, and category tags. Accepts an optional limit parameter to restrict the result count.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ffundraising-rounds#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Ffundraising-rounds#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/fundraising-rounds"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/fundraising-rounds', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/fundraising-rounds", {});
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
	result, err := c.Run(ctx, "crypto-market/fundraising-rounds", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/fundraising-rounds` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |

## Details

This endpoint returns details on recent fundraising rounds across the cryptocurrency market. Each entry includes project names, round stages, amounts raised in USD, dates, and participating investors. No parameters are required by default, though an optional limit can restrict the number of records returned.

### Use cases

- Track venture capital activity across decentralized finance protocols and blockchain ecosystems.
- Monitor capital inflows and round valuations for early-stage cryptocurrency startups.
- Identify active institutional venture firms investing in specific ecosystem categories.
- Display recent crypto deal announcements in research terminals and market dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/fundraising-rounds" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "fundraising_rounds",
  "count": 10,
  "platform": "crypto_market",
  "results": [
    {
      "categories": [
        "Avalanche Ecosystem"
      ],
      "collected_at": "2026-12-27T18:13:45+00:00",
      "date_label": "Dec 2026",
      "image_url": "https://crypto-fundraising.info/wp-content/uploads/projects/2025/02/ext_JPYCoin.png",
      "investors": [
        "Pegasus Tech Ventures"
      ],
      "platform": "crypto_market",
      "project_id": "50318",
      "project_name": "JPYC",
      "raised_usd": 3700000,
      "rank": 1,
      "round_label": "Series B",
      "symbol": "JPYC",
      "url": "https://crypto-fundraising.info/projects/jpy-coin"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of fundraising rounds returned in the response. |
| `results[].project_name` | The official name of the project securing investment. |
| `results[].project_id` | The internal platform identifier for the project. |
| `results[].round_label` | The funding stage classification, such as Series B or Unknown. |
| `results[].raised_usd` | The total capital raised in US dollars where disclosed. |
| `results[].date_label` | The month and year when the fundraising round occurred. |
| `results[].investors[]` | An participating investor or venture firm involved in the round. |
| `results[].categories[]` | A market sector or blockchain ecosystem tied to the project. |
| `results[].url` | The link to the project page. |

### Notes

- No parameters are required to run the query; calling it with an empty object returns the latest rounds.
- The limit parameter accepts an integer of 1 or higher to trim the number of items returned.
- When funding details are undisclosed, raised_usd may be omitted or investors may return as an empty list.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/fundraising-rounds.json`](../../../catalog/models/crypto-market/fundraising-rounds.json) · Store page: https://www.sandbase.ai/model/crypto-market/fundraising-rounds
