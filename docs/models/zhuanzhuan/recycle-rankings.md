# Zhuanzhuan Trade-In Rankings API: pricing, parameters and code examples

`zhuanzhuan/recycle-rankings` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Frecycle-rankings#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

List popular trade-in device models and price-reducing defect rankings on Zhuanzhuan by board category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/recycle-rankings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/recycle-rankings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("zhuanzhuan/recycle-rankings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "zhuanzhuan/recycle-rankings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/zhuanzhuan/recycle-rankings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `board` | string |  | Which list: hot_all (default), hot_apple or hot_android for the models people sell most; defect_appearance, defect_display, defect_repair, defect_function or defect_specs for the faults that lower a trade-in price.  |
| `page_token` | string |  | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token…  |

## Details

This endpoint retrieves Zhuanzhuan trade-in leaderboards, including the most traded phone models and lists of hardware defects that lower appraisal values. Callers select a target category using the board parameter and advance through pages using pagination tokens. Hot model boards deliver 10 models per page, while defect boards return between 4 and 8 items per page.

### Use cases

- Identify the most frequently recycled smartphone models across iOS and Android ecosystems.
- Analyze which hardware defects have the largest negative impact on used device trade-in valuations.
- Track shifting consumer trade-in volumes to monitor device replacement cycles over time.
- Surface high-demand secondhand phone models to prioritize refurbishment intake catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/recycle-rankings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `board` | string | No | Which list: hot_all (default), hot_apple or hot_android for the models people sell most; defect_appearance, defect_display, defect_repair, defect_function or defect_specs for the faults that lower a trade-in price. |
| `page_token` | string | No | Page token for search, seller_items, reviews, new_arrivals, recycle_market, recycle_deals, recycle_rankings and model_reviews. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. search and seller_items pages hold 16 items; model_reviews gives 23 on the first page and about 20 after. Each page is one call, and the last page has no next_page_token. reviews and recycle_market pages hold 20 rows; new_arrivals, recycle_deals and recycle_rankings pages hold 10. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "recycle_rankings",
  "count": 10,
  "next_page_token": "pt1.3d6Vg1rlfvTPB5VMbSI_m2_JuC73JpB8OiO8YICVH9v2K1Vm8repUvuKtD4Dkp9mtzy-K4Dp_7VL52A7MhAe_3N2GPPiwnbRtdkcQdTWr0yan5SZ7popH9VA5FXz0u3-s8es8a7CMzENTfSeIWKd_A8rz...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "zhuanzhuan",
  "results": [
    {
      "board_name": "热门总榜",
      "collected_at": "2026-12-27T08:48:13+00:00",
      "details": [],
      "hot_value": 386385,
      "image_url": "https://pic1.zhuanstatic.com/zhuanzh/379e43d7-3897-4871-9cd9-729d5af33591.jpg",
      "model_id": "1011386",
      "platform": "zhuanzhuan",
      "rank": 1,
      "rank_type": "hot",
      "title": "iPhone 17 Pro Max"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].board_name` | Localized name of the active trade-in leaderboard. |
| `results[].model_id` | Unique identifier for the device model. |
| `results[].title` | Name of the device model. |
| `results[].rank` | Numerical position of the item on the selected board. |
| `results[].hot_value` | Popularity score reflecting trade-in frequency for the model. |
| `results[].image_url` | Web address for the product image. |
| `results[].rank_type` | Board classification type for the ranking entry. |
| `next_page_token` | Token to pass into page_token on the following call to retrieve the next page. |
| `pagination.has_more` | Boolean indicator showing if additional result pages exist. |

### Notes

- Set board to hot_all, hot_apple, or hot_android for volume rankings, or choose defect_appearance, defect_display, defect_repair, defect_function, or defect_specs for defect impacts.
- Omit page_token on the first request, then pass the returned next_page_token without modifying other parameters.
- Model boards return 10 items per page, while defect boards return between 4 and 8 items per page; the final page omits next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/recycle-rankings.json`](../../../catalog/models/zhuanzhuan/recycle-rankings.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/recycle-rankings
