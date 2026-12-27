# Zhuanzhuan Gold Trade-In Prices API: pricing, parameters and code examples

`zhuanzhuan/gold-price` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fgold-price#inspect)

**Price:** from $0.025001 per run, depending on parameters · **Modes:** sync

Get the current gold trade-in valuation and approximately 30 days of daily historical rates from Zhuanzhuan. This endpoint requires no input parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.025001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.025001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/gold-price"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/gold-price', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("zhuanzhuan/gold-price", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "zhuanzhuan/gold-price", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/zhuanzhuan/gold-price` with the body above minus `model`.

## Details

This endpoint returns the live gold trade-in quote per gram from Zhuanzhuan alongside recent daily historical records. It reports timestamps in UTC, currency in CNY, and weight units in grams. No request parameters are required.

### Use cases

- Track daily fluctuations in Zhuanzhuan gold recycling rates.
- Compare secondary market gold trade-in valuations against spot market benchmarks.
- Display 30-day gold trade-in price trends on asset tracking dashboards.
- Trigger automated notifications when gold trade-in rates cross specific thresholds.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/gold-price" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "gold_price",
  "platform": "zhuanzhuan",
  "results": {
    "collected_at": "2026-12-27T08:47:59+00:00",
    "currency": "CNY",
    "history": [
      {
        "date": "2026-11-27",
        "price_per_gram": 778.51
      }
    ],
    "platform": "zhuanzhuan",
    "price_per_gram": 781,
    "quote_id": "3149956",
    "quoted_at": "2026-12-27T08:47:45+00:00",
    "unit": "g"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.price_per_gram` | Current gold trade-in quote per gram. |
| `results.currency` | Currency code for the valuation, typically CNY. |
| `results.unit` | Weight unit for the quote, typically grams. |
| `results.quote_id` | Unique identifier assigned to the price quote. |
| `results.quoted_at` | Timestamp in ISO 8601 UTC format indicating when the platform generated the quote. |
| `results.collected_at` | Timestamp in ISO 8601 UTC format indicating when the quote was recorded. |
| `results.history[].date` | Calendar date of the historical price entry in YYYY-MM-DD format. |
| `results.history[].price_per_gram` | Trade-in price per gram recorded on the historical date. |

### Notes

- This endpoint requires no request body or query parameters.
- Historical data includes approximately 30 days of daily price points.
- Timestamps are formatted according to ISO 8601 with UTC offsets.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/gold-price.json`](../../../catalog/models/zhuanzhuan/gold-price.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/gold-price
