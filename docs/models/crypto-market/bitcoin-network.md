# Crypto Market Bitcoin Network Status API: pricing, parameters and code examples

`crypto-market/bitcoin-network` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fbitcoin-network#inspect)

**Price:** $0.002937 per run in this example (actual price may vary) · **Modes:** sync

Get real-time Bitcoin network metrics including recommended transaction fees, current difficulty, hash rate, and historical difficulty adjustments based on a specified time window.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002937 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002937)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fbitcoin-network#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fbitcoin-network#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/bitcoin-network"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/bitcoin-network', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/bitcoin-network", {});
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
	result, err := c.Run(ctx, "crypto-market/bitcoin-network", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/bitcoin-network` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string |  | How far back the difficulty adjustments go: 1m (default), 3m or 1y.  |

## Details

This endpoint returns key operational metrics for the Bitcoin network, including recommended fee rates across various confirmation speeds, hash rate, and latest block height. It also provides a history of difficulty adjustments across a chosen duration. An optional period parameter configures how far back historical adjustments extend.

### Use cases

- Estimate optimal transaction fee rates in satoshis per virtual byte for different confirmation targets.
- Monitor total network computational capacity and current mining difficulty levels.
- Track the latest confirmed block height to evaluate blockchain synchronization.
- Analyze historical mining difficulty adjustments across monthly, quarterly, or yearly intervals.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/bitcoin-network" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `period` | string | No | How far back the difficulty adjustments go: 1m (default), 3m or 1y. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "bitcoin_network",
  "platform": "crypto_market",
  "results": {
    "collected_at": "2026-12-27T18:13:25+00:00",
    "current_difficulty": 126670117964737.3,
    "current_hashrate_hs": 880053377502388800000,
    "difficulty_history": [
      {
        "adjustment": 0.9282320141792297,
        "difficulty": 134676186573113.9,
        "height": 979776,
        "recorded_at": "2026-12-12T07:16:40+00:00"
      }
    ],
    "economy_fee_sat_vb": 1,
    "fastest_fee_sat_vb": 3,
    "half_hour_fee_sat_vb": 1,
    "hour_fee_sat_vb": 1,
    "latest_block_height": 981792,
    "minimum_fee_sat_vb": 1,
    "platform": "crypto_market",
    "updated_at": "2026-12-27T18:13:25+00:00"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.current_difficulty` | Current mining difficulty target of the Bitcoin network. |
| `results.current_hashrate_hs` | Estimated total network hash rate expressed in hashes per second. |
| `results.latest_block_height` | Highest block index recorded on the network at collection time. |
| `results.fastest_fee_sat_vb` | Recommended transaction fee rate in satoshis per virtual byte for priority confirmation. |
| `results.hour_fee_sat_vb` | Recommended transaction fee rate in satoshis per virtual byte for confirmation within one hour. |
| `results.difficulty_history[].difficulty` | Target difficulty value established at the specified block height. |
| `results.difficulty_history[].adjustment` | Relative change factor applied during the difficulty adjustment event. |
| `results.difficulty_history[].height` | Block height at which the difficulty adjustment took place. |

### Notes

- The optional period parameter accepts 1m, 3m, or 1y, defaulting to 1m when omitted.
- All recommended fee metrics are expressed in satoshis per virtual byte.
- An empty request payload returns the latest network snapshot with one month of difficulty history.

### Pricing

$0.002937 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/bitcoin-network.json`](../../../catalog/models/crypto-market/bitcoin-network.json) · Store page: https://www.sandbase.ai/model/crypto-market/bitcoin-network
