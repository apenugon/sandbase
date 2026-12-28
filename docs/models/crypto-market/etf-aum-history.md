# Crypto Market ETF Assets Over Time API: pricing, parameters and code examples

`crypto-market/etf-aum-history` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fetf-aum-history#inspect)

**Price:** $0.018063 per run in this example (actual price may vary) · **Modes:** sync

Get historical assets under management for Bitcoin and Ethereum exchange-traded funds across custom time intervals. Filter records by fund category and select historical ranges up to full history.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.018063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.018063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fetf-aum-history#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fetf-aum-history#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/etf-aum-history"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/etf-aum-history', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/etf-aum-history", {});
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
	result, err := c.Run(ctx, "crypto-market/etf-aum-history", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/etf-aum-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `range` | string |  | How far back: 30d (default), 90d, 1y or all.  |
| `category` | string |  | Which funds: all (default), btc or eth.  |

## Details

This endpoint returns daily assets under management for Bitcoin and Ethereum exchange-traded funds. It accepts optional filters for fund category and historical duration such as 30 days, 90 days, or one year. A limit parameter can also restrict the total number of items returned.

### Use cases

- Track historical institutional capital allocations into spot Bitcoin and Ethereum ETFs over time.
- Compare daily valuation shifts between Bitcoin and Ethereum fund holdings.
- Build time-series charts displaying total crypto ETF assets for market research dashboards.
- Analyze the relationship between aggregate ETF assets under management and spot cryptocurrency prices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/etf-aum-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | Which funds: all (default), btc or eth. |
| `range` | string | No | How far back: 30d (default), 90d, 1y or all. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "etf_aum_history",
  "count": 30,
  "platform": "crypto_market",
  "results": [
    {
      "btc_aum_usd": 79210175121.93,
      "category": "all",
      "collected_at": "2026-12-27T18:13:37+00:00",
      "date": "2026-11-28",
      "eth_aum_usd": 14488452608.8,
      "platform": "crypto_market",
      "recorded_at": "2026-11-28T00:00:00+00:00",
      "total_aum_usd": 93698627730.73
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of data points returned in the response. |
| `results[].date` | Calendar date for the asset snapshot in YYYY-MM-DD format. |
| `results[].category` | Fund category covered by the record, such as all, btc, or eth. |
| `results[].btc_aum_usd` | Total assets under management across Bitcoin ETFs in US dollars. |
| `results[].eth_aum_usd` | Total assets under management across Ethereum ETFs in US dollars. |
| `results[].total_aum_usd` | Combined total assets under management across tracked ETFs in US dollars. |
| `results[].recorded_at` | ISO 8601 timestamp representing the official valuation time. |
| `results[].collected_at` | ISO 8601 timestamp representing when the data point was ingested. |

### Notes

- The category parameter accepts all, btc, or eth, defaulting to all when omitted.
- The range parameter accepts 30d, 90d, 1y, or all, with 30d selected by default.
- The limit parameter must be a positive integer and only trims the maximum number of returned records.

### Pricing

$0.018063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/etf-aum-history.json`](../../../catalog/models/crypto-market/etf-aum-history.json) · Store page: https://www.sandbase.ai/model/crypto-market/etf-aum-history
