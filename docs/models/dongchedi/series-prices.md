# Dongchedi Car Model Prices by City API: pricing, parameters and code examples

`dongchedi/series-prices` · data API · Dongchedi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dongchedi.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dongchedi%2Fseries-prices#inspect)

**Price:** from $0.039521 per run, depending on parameters · **Modes:** sync

List trim-level vehicle pricing for a specific car model in a Chinese city, including official guide figures, local dealer quotes, and average reported owner costs. Provide a car series ID or model URL along with an optional city name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.039521 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.039521)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dongchedi/series-prices", "series_id": "5952"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dongchedi/series-prices', {'series_id': '5952'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("dongchedi/series-prices", {
  "series_id": "5952"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "dongchedi/series-prices", sandbase.Params{
	"series_id": "5952",
})
```

Same call via the path form: `POST /v1/api/dongchedi/series-prices` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | City name in Chinese; Beijing when left out.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `series_id` | string | yes | Car model number, such as 5952, or the model's dongchedi.com link; new_cars returns it.  |

## Details

This endpoint returns pricing data for each trim version of a car model within a selected city. Results show manufacturer guide values, local dealer quotes, dealer discounts, and aggregate owner-reported transaction amounts. Requests require a model identifier or series link, defaulting to Beijing if no city is specified.

### Use cases

- Compare manufacturer suggested retail figures against regional dealer quotes across vehicle trims.
- Evaluate reported owner acquisition costs and sample counts in specific municipal markets.
- Track local dealer discount levels and price cuts for targeted vehicle lines.
- Assess geographic price differences for the same model across multiple Chinese cities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dongchedi/series-prices" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series_id": "5952"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `series_id` | string | Yes | Car model number, such as 5952, or the model's dongchedi.com link; new_cars returns it. |
| `city` | string | No | City name in Chinese; Beijing when left out. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "series_prices",
  "count": 9,
  "platform": "dongchedi",
  "results": [
    {
      "brand_name": "比亚迪",
      "car_id": "263905",
      "city": "北京",
      "collected_at": "2026-12-27T16:39:13+08:00",
      "currency": "CNY",
      "dealer_price": 65900,
      "name": "2027款 活力版",
      "official_price": 65900,
      "owner_paid_price": 63000,
      "owner_price_sample_count": 83,
      "owner_total_price": 69200,
      "platform": "dongchedi",
      "price_cut": 0,
      "province": "北京",
      "rank": 1,
      "series_id": "5952",
      "series_name": "海鸥",
      "url": "https://www.dongchedi.com/auto/series/5952",
      "year": 2027
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].brand_name` | Name of the vehicle manufacturer in Chinese. |
| `results[].series_name` | Name of the vehicle model series. |
| `results[].name` | Specific trim or version designation of the vehicle. |
| `results[].official_price` | Manufacturer guide price in Chinese Yuan. |
| `results[].dealer_price` | Dealer quoted price in the target city in Chinese Yuan. |
| `results[].price_cut` | Reduction amount between the official price and the local dealer price. |
| `results[].owner_paid_price` | Average bare vehicle transaction cost reported by local owners. |
| `results[].owner_price_sample_count` | Total number of owner submissions used to calculate the average transaction cost. |
| `results[].city` | City where the quotes and owner records were recorded. |

### Notes

- The series_id parameter accepts either a numeric identifier such as '5952' or a full Dongchedi series URL.
- The city parameter requires the city name in simplified Chinese characters and defaults to Beijing when omitted.
- The limit parameter caps the number of returned trim records, but omitting it returns all available trims.

### Pricing

$0.039521 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dongchedi/series-prices.json`](../../../catalog/models/dongchedi/series-prices.json) · Store page: https://www.sandbase.ai/model/dongchedi/series-prices
