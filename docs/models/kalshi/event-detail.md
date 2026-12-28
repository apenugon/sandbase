# Kalshi Event and Market Details API: pricing, parameters and code examples

`kalshi/event-detail` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fevent-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Retrieve comprehensive details for a specific Kalshi event along with all of its underlying contract markets using an event ticker or URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fevent-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fevent-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/event-detail", "event_ticker": "https://kalshi.com/markets/kxfeddecision-27jan"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/event-detail', {'event_ticker': 'https://kalshi.com/markets/kxfeddecision-27jan'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/event-detail", {
  "event_ticker": "https://kalshi.com/markets/kxfeddecision-27jan"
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
	result, err := c.Run(ctx, "kalshi/event-detail", sandbase.Params{
		"event_ticker": "https://kalshi.com/markets/kxfeddecision-27jan",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/event-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `event_ticker` | string | yes | An event ticker such as KXFEDDECISION-27JAN, or the event's kalshi.com link.  |

## Details

This endpoint provides complete information on a Kalshi event, including all associated contract markets, price quotes, open interest, and settlement sources. It requires an event ticker or direct market page URL as the query parameter.

### Use cases

- Track bid-ask spreads and the latest contract prices across all outcomes in an event.
- Monitor open interest and trailing 24-hour volume across individual event markets.
- Check official settlement sources and resolution rules for contract determination.
- Determine if contract outcomes within an event are mutually exclusive.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/event-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_ticker": "https://kalshi.com/markets/kxfeddecision-27jan"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_ticker` | string | Yes | An event ticker such as KXFEDDECISION-27JAN, or the event's kalshi.com link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "event_detail",
  "platform": "kalshi",
  "results": {
    "category": "Economics",
    "event_ticker": "KXFEDDECISION-27JAN",
    "image_url": "https://assets.kalshi.com/series-images-webp/KXFEDDECISION.webp",
    "is_mutually_exclusive": true,
    "market_count": 5,
    "markets": [
      {
        "close_at": "2027-01-27T18:59:00+00:00",
        "last_price": 0.01,
        "no_ask": 1,
        "no_bid": 0.99,
        "open_interest": 168586.65,
        "previous_price": 0.01,
        "status": "open",
        "ticker": "KXFEDDECISION-27JAN-C26",
        "title": "Will the Federal Reserve Cut rates by >25bps at their January 2027 meeting?",
        "volume": 184236.57,
        "volume_24h": 93,
        "yes_ask": 0.01,
        "yes_bid": 0,
        "yes_subtitle": "Cut >25bps"
      }
    ],
    "platform": "kalshi",
    "series_ticker": "KXFEDDECISION",
    "settlement_sources": [
      {
        "name": "Federal Reserve",
        "url": "https://www.federalreserve.gov"
      }
    ],
    "strike_at": "2027-01-27T19:00:00+00:00",
    "subtitle": "On Jan 27, 2027",
    "title": "Fed decision in Jan 2027?",
    "updated_at": "2026-11-30T23:33:29+00:00",
    "url": "https://kalshi.com/markets/kxfeddecision-27jan"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.event_ticker` | Identifier code representing the parent event. |
| `results.is_mutually_exclusive` | Indicator showing whether only one market outcome can resolve to true. |
| `results.markets[].ticker` | Unique contract ticker for an individual market within the event. |
| `results.markets[].last_price` | Most recent execution price for the market contract. |
| `results.markets[].open_interest` | Total active contracts currently held by market participants. |
| `results.markets[].volume_24h` | Total trading volume recorded over the past 24 hours. |
| `results.markets[].yes_bid` | Highest pending bid price for the Yes outcome. |
| `results.settlement_sources[].url` | External web address used to determine the final outcome. |

### Notes

- The event_ticker input accepts either a standard ticker identifier or a full kalshi.com market link.
- Prices are reported as decimal fractions ranging between 0 and 1.
- The markets array contains all contract variations associated with the event.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/event-detail.json`](../../../catalog/models/kalshi/event-detail.json) · Store page: https://www.sandbase.ai/model/kalshi/event-detail
