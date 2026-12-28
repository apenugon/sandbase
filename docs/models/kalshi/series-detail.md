# Kalshi Series Details API: pricing, parameters and code examples

`kalshi/series-detail` · data API · Kalshi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/kalshi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=kalshi%2Fseries-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get regulatory terms, settlement sources, and trading prohibitions for a specific Kalshi market series using its ticker.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fseries-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=kalshi%2Fseries-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kalshi/series-detail", "series_ticker": "KXFEDDECISION"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kalshi/series-detail', {'series_ticker': 'KXFEDDECISION'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("kalshi/series-detail", {
  "series_ticker": "KXFEDDECISION"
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
	result, err := c.Run(ctx, "kalshi/series-detail", sandbase.Params{
		"series_ticker": "KXFEDDECISION",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/kalshi/series-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `series_ticker` | string | yes | A series ticker such as KXFEDDECISION, from series, search or events rows.  |

## Details

This endpoint returns specifications and regulatory metadata for a single Kalshi series. It provides the official contract certification document, designated settlement sources, fee structure, and participant restrictions. Requests require an exact series ticker identifier.

### Use cases

- Verify official contract terms and regulatory documentation for a series.
- Identify third-party settlement data sources used to resolve contracts.
- Check participant eligibility rules and trading prohibitions for compliance review.
- Categorize market lines by fee structures, recurrence frequency, and tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kalshi/series-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series_ticker": "KXFEDDECISION"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `series_ticker` | string | Yes | A series ticker such as KXFEDDECISION, from series, search or events rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series_detail",
  "platform": "kalshi",
  "results": {
    "category": "Economics",
    "contract_url": "https://assets.kalshi.com/regulatory/product-certifications/FEDDECISION.pdf",
    "fee_type": "quadratic_with_maker_fees",
    "frequency": "custom",
    "platform": "kalshi",
    "series_ticker": "KXFEDDECISION",
    "settlement_sources": [
      {
        "name": "Federal Reserve",
        "url": "https://www.federalreserve.gov"
      }
    ],
    "tags": [
      "Fed"
    ],
    "title": "Fed meeting",
    "trading_prohibitions": [
      "Persons who are employed by any of the Source Agencies are not permitted to trade on the Contract."
    ]
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.series_ticker` | The unique ticker symbol identifying the series. |
| `results.title` | The human-readable title of the series. |
| `results.category` | The market sector or domain classification for the series. |
| `results.contract_url` | The link to the official regulatory product certification document. |
| `results.fee_type` | The fee calculation model applied to trades within the series. |
| `results.frequency` | The recurrence schedule or cadence for events in the series. |
| `results.settlement_sources[].name` | The name of an organization providing data to resolve contracts. |
| `results.settlement_sources[].url` | The website address of the settlement data provider. |
| `results.trading_prohibitions[]` | A rule defining who is barred from holding or trading positions in the series. |

### Notes

- The series_ticker parameter expects an exact identifier string, such as KXFEDDECISION.
- Valid tickers can be retrieved from event or search responses.
- Settlement sources and trading prohibitions are returned as lists containing one or more items.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kalshi/series-detail.json`](../../../catalog/models/kalshi/series-detail.json) · Store page: https://www.sandbase.ai/model/kalshi/series-detail
