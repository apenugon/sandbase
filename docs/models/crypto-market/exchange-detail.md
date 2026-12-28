# Crypto Market Exchange Details API: pricing, parameters and code examples

`crypto-market/exchange-detail` · data API · Crypto Market · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crypto-market.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crypto-market%2Fexchange-detail#inspect)

**Price:** $0.002063 per run in this example (actual price may vary) · **Modes:** sync

Get detailed profile information, fee structures, launch dates, and official URLs for a specific cryptocurrency exchange using its slug.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002063 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002063)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fexchange-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crypto-market%2Fexchange-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-market/exchange-detail", "slug": "binance"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crypto-market/exchange-detail', {'slug': 'binance'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crypto-market/exchange-detail", {
  "slug": "binance"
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
	result, err := c.Run(ctx, "crypto-market/exchange-detail", sandbase.Params{
		"slug": "binance",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crypto-market/exchange-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `slug` | string | yes | Short name of the exchange, such as binance or coinbase-exchange.  |

## Details

This endpoint provides metadata and operational profiles for individual cryptocurrency exchanges. It returns fee schedules, launch dates, platform status, and official web links. Users must provide the exchange slug in the request body.

### Use cases

- Displaying cryptocurrency exchange fee comparisons across platforms.
- Auditing official exchange social profiles and website domains.
- Tracking exchange launch dates and active operating statuses.
- Populating exchange directory profile pages with descriptions and logos.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crypto-market/exchange-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"slug": "binance"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `slug` | string | Yes | Short name of the exchange, such as binance or coinbase-exchange. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "exchange_detail",
  "platform": "crypto_market",
  "results": {
    "blog_urls": [
      "https://www.binance.com/en/blog"
    ],
    "collected_at": "2026-12-27T18:13:38+00:00",
    "description": "## What Is Binance?\n\nBinance is the world’s largest cryptocurrency exchange by user count and trading volume, with over $217 billion in daily volume across s...",
    "exchange_id": "270",
    "fee_urls": [
      "https://www.binance.com/en/fee/schedule"
    ],
    "is_active": true,
    "launched_at": "2017-07-14T00:00:00+00:00",
    "logo_url": "https://s2.coinmarketcap.com/static/img/exchanges/64x64/270.png",
    "maker_fee_pct": 0.02,
    "name": "Binance",
    "platform": "crypto_market",
    "slug": "binance",
    "taker_fee_pct": 0.04,
    "twitter_urls": [
      "https://twitter.com/binance"
    ],
    "updated_at": "2026-12-27T18:13:38+00:00",
    "url": "https://coinmarketcap.com/exchanges/binance/",
    "website_urls": [
      "https://www.binance.com/"
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific query action executed by the platform. |
| `results.description` | Markdown-formatted text summarizing the exchange background and operations. |
| `results.fee_urls[]` | Direct URLs linking to the official exchange fee schedule. |
| `results.is_active` | Indicates whether the exchange is currently active and operating. |
| `results.launched_at` | The timestamp indicating when the exchange officially launched. |
| `results.maker_fee_pct` | The baseline maker trading fee percentage charged by the exchange. |
| `results.name` | The standard display name of the cryptocurrency exchange. |
| `results.slug` | The unique URL-friendly identifier string for the exchange. |
| `results.taker_fee_pct` | The baseline taker trading fee percentage charged by the exchange. |
| `results.website_urls[]` | Web addresses for the exchange's official primary website. |

### Notes

- The slug parameter accepts standard lower-case exchange identifiers such as binance or coinbase-exchange.
- Social and documentation links are returned as lists of string URLs.
- Timestamps for launch and collection follow the ISO 8601 format.

### Pricing

$0.002063 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crypto-market/exchange-detail.json`](../../../catalog/models/crypto-market/exchange-detail.json) · Store page: https://www.sandbase.ai/model/crypto-market/exchange-detail
