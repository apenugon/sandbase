# Polymarket Portfolio Value API: pricing, parameters and code examples

`polymarket/value` · data API · Polymarket · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/polymarket.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=polymarket%2Fvalue#inspect)

**Price:** $0.012 per call · **Modes:** sync

Current USD value of a wallet's open positions, optionally limited to given markets.

## Pricing

- **$0.012 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=polymarket%2Fvalue#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=polymarket%2Fvalue#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "polymarket/value", "user": "0xfe787d2da716d60e8acff57fb87eb13cd4d10319"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('polymarket/value', {'user': '0xfe787d2da716d60e8acff57fb87eb13cd4d10319'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("polymarket/value", {
  "user": "0xfe787d2da716d60e8acff57fb87eb13cd4d10319"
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
	result, err := c.Run(ctx, "polymarket/value", sandbase.Params{
		"user": "0xfe787d2da716d60e8acff57fb87eb13cd4d10319",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/polymarket/value` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `user` | string | yes | The wallet whose portfolio value to return. Required.  |
| `condition` | string |  | Comma-separated `condition_id`s (at most 20 distinct values); omit for the full portfolio.  |

## Details

Returns the current USD value of a wallet's open positions on Polymarket. It needs a wallet address in `user`, and it can limit the total to specific markets with `condition`.

### Use cases

- Track the total size of a trader's open Polymarket portfolio over time.
- Rank a list of wallets by the current value of their open positions.
- Check how much of a wallet's value sits in one market by passing that market's `condition_id`.
- Show a portfolio balance next to a wallet's positions in a dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/polymarket/value" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user": "0xfe787d2da716d60e8acff57fb87eb13cd4d10319"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user` | string | Yes | The wallet whose portfolio value to return. Required. |
| `condition` | string | No | Comma-separated `condition_id`s (at most 20 distinct values); omit for the full portfolio. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "proxy_wallet": "0xfe787d2da716d60e8acff57fb87eb13cd4d10319",
    "value": 185559.3014
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.proxy_wallet` | The wallet address the value belongs to. It matches the `user` you sent in this example. |
| `data.value` | Current USD value of the wallet's open positions. It covers the full portfolio, or only the markets listed in `condition`. |

### Notes

- `user` is a wallet address in `0x` hex format.
- `condition` takes up to 20 distinct `condition_id` values separated by commas. Leave it out to value the full portfolio.
- To see which positions make up the value, call [Polymarket Wallet Positions](/apis/polymarket/positions).
- To find `condition_id` values for markets, call [Polymarket List markets](/apis/polymarket/markets).

### Pricing

$0.012 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/polymarket/value.json`](../../../catalog/models/polymarket/value.json) · Store page: https://www.sandbase.ai/model/polymarket/value
