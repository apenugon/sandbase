# Kalshi Combo Events API: pricing, parameters and code examples

`kalshi/combo-events` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fcombo-events#inspect)

**Price:** $0.009584 per run in this example (actual price may vary) · **Modes:** sync

List combo events from Kalshi with pagination support. Accepts an optional page token to browse sequential pages of results.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009584 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009584)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcombo-events#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fcombo-events#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/combo-events"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/combo-events', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/combo-events", {});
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
	result, err := c.Run(ctx, "kalshi/combo-events", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/combo-events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns combo events available on Kalshi, providing 20 entries per page. Combo events represent bundled or cross-category propositions that do not appear in the standard events endpoint. The only input is an optional page token used to navigate across result sets.

### Use cases

- Identify available multi-market combo contracts across political and economic topics.
- Extract combo event tickers to reference specific bundled market offerings.
- Index ranked exotic market listings for external analytics dashboards.
- Monitor new cross-category event additions by scanning the top ranks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/combo-events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "combo_events",
  "count": 20,
  "next_page_token": "pt1.Lv4AXP7IlwHV3368PIszoqE5we-I5OwnvNIlXaSHjSydlBeyT3l2AOSJ-xSXaIu0fm1gPC5fBIdnD4s3YMYnRpWGDQoMFOcRCambb_fTNQ4GVBwrH3dSCZq6D6IGgyFFJeyEzKui3oMiGLnYjR2sPjTUK...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "kalshi",
  "results": [
    {
      "category": "Exotics",
      "event_ticker": "KXMVECROSSCATEGORY-S2026ZZZTUDHD3F57BDQW",
      "platform": "kalshi",
      "rank": 1,
      "series_ticker": "KXMVECROSSCATEGORY",
      "title": "Florida Governor winner?"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of combo event records returned in the current response. |
| `next_page_token` | Opaque cursor string required to retrieve the next page of results. |
| `pagination.has_more` | True if additional pages are available beyond the current response. |
| `pagination.page` | Current page number in the active query sequence. |
| `results[].category` | Category classification for the combo event. |
| `results[].event_ticker` | Unique ticker identifier for the combo event. |
| `results[].rank` | Numerical sort rank of the combo event. |
| `results[].series_ticker` | Identifier of the parent series associated with the combo event. |
| `results[].title` | Headline question or proposition describing the combo event. |

### Notes

- Each call delivers a maximum of 20 combo events per page.
- Leave page_token empty for the initial call, then provide the returned next_page_token to fetch subsequent pages.
- The final page of results contains no next_page_token value.

### Pricing

$0.009584 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/combo-events.json`](../../../catalog/models/kalshi/combo-events.json) · Store page: https://www.sandbase.ai/model/kalshi/combo-events
