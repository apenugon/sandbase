# Kalshi Event Search API: pricing, parameters and code examples

`kalshi/search` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fsearch#inspect)

**Price:** $0.010209 per run in this example (actual price may vary) · **Modes:** sync

Search Kalshi events by keyword to inspect active markets, traded contract volumes, and series metadata.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.010209 |
| limit=50 | 0.010209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010209 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 50) * 1.0)) / 50.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/search", "keyword": "bitcoin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/search', {'keyword': 'bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/search", {
  "keyword": "bitcoin"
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
	result, err := c.Run(ctx, "kalshi/search", sandbase.Params{
		"keyword": "bitcoin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. default `50`; range 1–50 |
| `keyword` | string | yes | Words to find in events and series, such as bitcoin, up to 100 characters.  |

## Details

This endpoint returns up to 50 Kalshi prediction events matching a specified keyword. Each record includes market counts, traded contract volume figures, and series tickers. Users provide a search phrase and an optional row limit.

### Use cases

- Find prediction markets associated with specific financial assets or political events.
- Screen for Kalshi events with high contract trading volume.
- Retrieve event tickers to query detailed sub-market outcomes.
- Track the number of active markets per event series.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "bitcoin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in events and series, such as bitcoin, up to 100 characters. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 50). Billed per block of 50 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 40,
  "platform": "kalshi",
  "results": [
    {
      "active_market_count": 1,
      "category": "Crypto",
      "event_ticker": "KXBTC15M-26DEC271315",
      "is_trending": false,
      "market_count": 1,
      "platform": "kalshi",
      "rank": 1,
      "recent_volume": 1809741,
      "series_ticker": "KXBTC15M",
      "series_title": "BTC 15 min",
      "title": "BTC 15 min · $50,169.93 target",
      "volume": 2025164
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of events returned in the response. |
| `results[].event_ticker` | Unique identifier for the event on Kalshi. |
| `results[].title` | Display title describing the event. |
| `results[].series_ticker` | Ticker symbol of the overarching series that groups related events. |
| `results[].category` | Market category classifying the event, such as Crypto. |
| `results[].active_market_count` | Number of open, tradable markets currently within the event. |
| `results[].market_count` | Total count of markets tied to the event. |
| `results[].volume` | Total contract volume traded across markets in this event. |
| `results[].recent_volume` | Recent traded contract volume for the event. |
| `results[].is_trending` | Boolean flag indicating whether the event is marked as trending. |

### Notes

- Keywords accept strings up to 100 characters in length.
- The limit parameter controls the number of results returned, accepting values between 1 and 50 with a default of 50.
- Event tickers obtained from results can serve as identifiers for downstream market detail endpoints.

### Pricing

$0.010209 per block of 50 rows: the default 50 rows cost $0.010209, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/search.json`](../../../catalog/models/kalshi/search.json) · Store page: https://www.sandbase.ai/model/kalshi/search
