# Kalshi Event List API: pricing, parameters and code examples

`kalshi/events` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fevents#inspect)

**Price:** $0.010209 per run in this example (actual price may vary) · **Modes:** sync

List prediction market events from Kalshi with contract previews and metadata. Filter events by status or series ticker, and traverse results using pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.010209 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.010209)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fevents#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fevents#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/events', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/events", {});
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
	result, err := c.Run(ctx, "kalshi/events", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `status` | string |  | open (default), closed or settled.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `series_ticker` | string |  | Keep one series: its ticker, such as KXFEDDECISION, from series or search rows.  |

## Details

This endpoint returns Kalshi prediction market events along with short market previews and category classifications. Requests return 50 events per page and default to open status. Optional filters include filtering by series ticker or event status such as closed or settled.

### Use cases

- Track active prediction events across topical categories such as elections, economics, and technology.
- Filter events belonging to a specific series ticker symbol like macroeconomic decisions.
- Review closed or settled events to evaluate historical contract outcomes.
- Display event summaries alongside recent contract trade prices.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `series_ticker` | string | No | Keep one series: its ticker, such as KXFEDDECISION, from series or search rows. |
| `status` | string | No | open (default), closed or settled. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "events",
  "count": 50,
  "next_page_token": "pt1.vwwqDvuhtUglD_oZrxJYyp5hTwBR5f08XF4gJXzz2rHeefffNcwPszemci7brpsYuH8-3wDjlpzxG78zdo9vpM1UqDj53UWXRp0wJXCoYSK22v2jhkfdLzYj3p04Bbu4TdNBKR2M6kfmZMKRBu7GL5T_i...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kalshi",
  "results": [
    {
      "category": "Science and Technology",
      "event_ticker": "KXELONMARS-99",
      "is_mutually_exclusive": false,
      "market_count": 1,
      "markets": [
        {
          "last_price": 0.11,
          "ticker": "KXELONMARS-99",
          "title": "Will Elon Musk visit Mars before Aug 1, 2099?"
        }
      ],
      "platform": "kalshi",
      "rank": 1,
      "series_ticker": "KXELONMARS",
      "subtitle": "Before 2099",
      "title": "Will Elon Musk visit Mars in his lifetime?",
      "updated_at": "2026-11-30T23:22:10+00:00",
      "url": "https://kalshi.com/markets/kxelonmars-99"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of events returned in the current page. |
| `next_page_token` | The pagination token to supply in subsequent calls to fetch the next page. |
| `pagination.has_more` | A boolean indicating whether additional pages of events exist. |
| `results[].event_ticker` | The unique ticker symbol identifying the event. |
| `results[].title` | The title or question framing the event. |
| `results[].category` | The classification category assigned to the event. |
| `results[].is_mutually_exclusive` | A boolean indicating whether only one market outcome can resolve true within the event. |
| `results[].market_count` | The total number of individual markets associated with the event. |
| `results[].markets[].last_price` | The most recent trading price recorded for the specific market. |
| `results[].markets[].ticker` | The unique ticker symbol identifying the individual market contract. |

### Notes

- Responses return up to 50 events per page.
- To retrieve subsequent pages, supply next_page_token as the page_token parameter while keeping other parameters identical.
- The status parameter accepts open, closed, or settled, and defaults to open when omitted.
- The markets array contains a preview of contracts; complete market lists require checking the event detail endpoint.

### Pricing

$0.010209 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/events.json`](../../../catalog/models/kalshi/events.json) · Store page: https://www.sandbase.ai/model/kalshi/events
