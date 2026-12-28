# Crypto Market ETF Net Flows API: pricing, parameters and code examples

`crypto-market/etf-net-flows` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fetf-net-flows#inspect)

**Price:** $0.018063 per run in this example (actual price may vary) · **Modes:** sync

Get historical net inflow and outflow volumes for Bitcoin and Ethereum spot ETFs filtered by asset category and time range.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fetf-net-flows#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fetf-net-flows#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/etf-net-flows"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/etf-net-flows', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/etf-net-flows", {});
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
	result, err := c.Run(ctx, "crypto-market/etf-net-flows", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/etf-net-flows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `range` | string |  | How far back: 30d (default), 1y or all.  |
| `category` | string |  | Which funds: all (default), btc or eth.  |

## Details

This endpoint returns historical net capital flows for Bitcoin and Ethereum spot exchange-traded funds in US dollars. Users can filter by fund category, adjust the historical lookback period from 30 days to full history, and cap the number of returned records.

### Use cases

- Track daily institutional capital movement into and out of spot Bitcoin funds.
- Compare net capital inflows between Bitcoin and Ethereum exchange-traded products over a one-year horizon.
- Feed crypto ETF flow indicators into quantitative market models.
- Generate historical inflow charts for digital asset research reports.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/etf-net-flows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Which funds: all (default), btc or eth. |
| `range` | string | No | How far back: 30d (default), 1y or all. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "etf_net_flows",
  "count": 19,
  "platform": "crypto_market",
  "results": [
    {
      "aggregation": "daily",
      "btc_net_flow_usd": -423500000,
      "collected_at": "2026-12-27T18:13:36+00:00",
      "date": "2026-11-30",
      "eth_net_flow_usd": -107300000,
      "platform": "crypto_market",
      "recorded_at": "2026-11-30T00:00:00+00:00",
      "total_net_flow_usd": -535445563
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of records returned in the response. |
| `results[].date` | Calendar date associated with the fund flow record. |
| `results[].aggregation` | Time grouping applied to the entry, such as daily. |
| `results[].btc_net_flow_usd` | Net dollar volume moving into or out of Bitcoin spot ETFs. |
| `results[].eth_net_flow_usd` | Net dollar volume moving into or out of Ethereum spot ETFs. |
| `results[].total_net_flow_usd` | Combined net dollar flow across tracked cryptocurrency spot ETFs. |
| `results[].recorded_at` | ISO 8601 timestamp marking the start of the recorded flow interval. |
| `results[].collected_at` | ISO 8601 timestamp indicating when the platform logged the record. |

### Notes

- The category parameter accepts all, btc, or eth, defaulting to all.
- The range parameter accepts 30d, 1y, or all; queries spanning 30 days return daily data, while longer intervals group results.
- The limit parameter accepts an integer greater than or equal to 1 to restrict the maximum number of items returned.

### Pricing

$0.018063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/etf-net-flows.json`](../../../catalog/models/crypto-market/etf-net-flows.json) · Store page: https://www.sandbase.ai/model/crypto-market/etf-net-flows
