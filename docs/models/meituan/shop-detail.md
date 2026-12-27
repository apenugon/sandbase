# Meituan Shop Page Details API: pricing, parameters and code examples

`meituan/shop-detail` · data API · Meituan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/meituan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=meituan%2Fshop-detail#inspect)

**Price:** from $0.025001 per run, depending on parameters · **Modes:** sync

Retrieve profile details, locations, operational hours, ratings, vouchers, and active deals for a Meituan shop using its URL or shop ID.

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
  -d '{"model": "meituan/shop-detail", "url": "https://www.meituan.com/shop/1017683353"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('meituan/shop-detail', {'url': 'https://www.meituan.com/shop/1017683353'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("meituan/shop-detail", {
  "url": "https://www.meituan.com/shop/1017683353"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "meituan/shop-detail", sandbase.Params{
	"url": "https://www.meituan.com/shop/1017683353",
})
```

Same call via the path form: `POST /v1/api/meituan/shop-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The shop: its Meituan shop ID, a digit string such as 1017683353 (the shop_id on must_eat_list and must_play_list rows), or a Meituan shop link such as https://www.meituan.com/shop/1017683353 or…  |

## Details

This API returns detailed venue information for any business listed on Meituan, including restaurants, cinemas, and hotels. It extracts operational hours, geographic coordinates, average spend per person, and current promotions. Input a numeric Meituan shop ID or a full shop URL to query the data.

### Use cases

- Track active promotional vouchers and group deal prices across restaurant chains.
- Map store locations and service amenities such as parking and Wi-Fi across cities.
- Monitor review counts, average spend, and user ratings for competitive benchmarking.
- Extract structured business addresses, telephone numbers, and operating schedules.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/meituan/shop-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.meituan.com/shop/1017683353"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The shop: its Meituan shop ID, a digit string such as 1017683353 (the shop_id on must_eat_list and must_play_list rows), or a Meituan shop link such as https://www.meituan.com/shop/1017683353 or https://i.meituan.com/poi/1017683353. Links from other sites and other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "shop_detail",
  "platform": "meituan",
  "results": {
    "address": "大东区大什字街107号（大悦城B/E馆南侧50米,天宝国际酒店楼下）",
    "attributes": [
      {
        "name": "停车位",
        "value": "有停车位"
      }
    ],
    "avg_price": 84,
    "branch_name": "中街大悦城店",
    "category_ids": [
      "1"
    ],
    "channel": "food",
    "city": "沈阳",
    "city_id": "66",
    "collected_at": "2026-12-27T08:27:34+00:00",
    "currency": "CNY",
    "deal_count": 15,
    "deals": [
      {
        "currency": "CNY",
        "id": "1244658607",
        "image_url": "https://p0.meituan.net/200.0/deal/b4d1ae411f66e67663b364c6390337ee206510.jpg@364_0_938_938a%7C267h_267w_2e_90Q",
        "original_price": 200,
        "price": 182,
        "title": "200元代金券1张，可叠加",
        "type_label": "代金券",
        "url": "https://i.meituan.com/deal/1244658607.html"
      }
    ],
    "full_name": "萍姐火锅·公路夜市（中街大悦城店）",
    "has_takeaway": false,
    "id": "1017683353",
    "image_url": "https://img.meituan.net/440.0/content/643123403dfe6c971c2840d02962b36c147105.jpg",
    "latitude": 41.800989,
    "longitude": 123.468292,
    "name": "萍姐火锅·公路夜市",
    "neighborhood": "东中街",
    "neighborhood_id": "6609",
    "opening_hours_label": "周一至周日 10:30-24:00 2027-02-05至2027-02-07 休息",
    "past_deal_count": 65,
    "phones": [
      "13204025296"
    ],
    "platform": "meituan",
    "rating": 4.7,
    "rating_scale": 5,
    "review_count": 5988,
    "review_snippets": [
      "嘎嘎好吃，"
    ],
    "url": "https://www.meituan.com/shop/1017683353"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.full_name` | Complete commercial name of the merchant including its branch designation. |
| `results.category_ids[]` | List of Meituan category identifiers classifying the business type. |
| `results.avg_price` | Average spend per customer calculated in Chinese Yuan (CNY). |
| `results.latitude` | North-south geographical coordinate formatted in the GCJ-02 coordinate system. |
| `results.longitude` | East-west geographical coordinate formatted in the GCJ-02 coordinate system. |
| `results.rating` | Customer rating score evaluated against the 5-point scale. |
| `results.deals[].title` | Promotional title describing the specific voucher or group dining package. |
| `results.attributes[].name` | Descriptor for an on-site amenity or service feature, such as parking availability or Wi-Fi. |
| `results.review_snippets[]` | Excerpts from user reviews highlighted directly on the merchant page. |

### Notes

- Accepts a standalone numeric shop ID string or Meituan web links such as desktop /shop/ or mobile /poi/ URLs.
- Geographical coordinates use the GCJ-02 standard common to Chinese mapping services.
- Supplying a shop ID that does not exist yields an empty result set.
- Returns selected review highlights from the shop profile, not the complete user review history.

### Pricing

$0.025001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/meituan/shop-detail.json`](../../../catalog/models/meituan/shop-detail.json) · Store page: https://www.sandbase.ai/model/meituan/shop-detail
