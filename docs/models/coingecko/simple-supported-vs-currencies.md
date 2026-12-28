# CoinGecko Supported Currencies List API: pricing, parameters and code examples

`coingecko/simple-supported-vs-currencies` · data API · CoinGecko · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/coingecko.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=coingecko%2Fsimple-supported-vs-currencies#inspect)

**Price:** $0.008 per call · **Modes:** sync

Supported Currencies List from CoinGecko. Returns the official CoinGecko API response unchanged.

## Pricing

- **$0.008 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=coingecko%2Fsimple-supported-vs-currencies#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=coingecko%2Fsimple-supported-vs-currencies#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coingecko/simple-supported-vs-currencies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coingecko/simple-supported-vs-currencies', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("coingecko/simple-supported-vs-currencies", {});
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
	result, err := c.Run(ctx, "coingecko/simple-supported-vs-currencies", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/coingecko/simple-supported-vs-currencies` with the body above minus `model`.

## Details

Returns the list of currency codes that CoinGecko supports, as a flat JSON array of lowercase strings. The request takes no input.

### Use cases

- Fill a currency dropdown with only the codes CoinGecko supports.
- Check that a code such as `eth` or `btc` is on the supported list before you send it in another CoinGecko request.
- Compare the list with your own stored list to spot codes that were added or removed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coingecko/simple-supported-vs-currencies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  "btc"
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | The full response is an array. Each item is one supported currency code as a lowercase string. |
| `[0]` | The first code in the array. In the sample response it is `btc`. |
| `[1] / [2]` | Further codes in the array. In the sample response they are `eth` and `ltc`. |

### Notes

- The response is a JSON array of strings, not an object, so there are no named keys.
- To look up coin IDs, call [CoinGecko Coins List (ID Map)](/apis/coingecko/coins-list).
- To get market data for coins, call [CoinGecko Coins List with Market Data](/apis/coingecko/coins-markets).

### Pricing

$0.008 per successful call. Failed calls are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/coingecko/simple-supported-vs-currencies.json`](../../../catalog/models/coingecko/simple-supported-vs-currencies.json) · Store page: https://www.sandbase.ai/model/coingecko/simple-supported-vs-currencies
