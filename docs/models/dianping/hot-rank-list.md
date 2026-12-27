# Dianping Hot Rankings API: pricing, parameters and code examples

`dianping/hot-rank-list` · data API · Dianping · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/dianping.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dianping%2Fhot-rank-list#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

List ranked venues from a Dianping category hot ranking leaderboard using a ranking key or shared link.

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
  -d '{"model": "dianping/hot-rank-list", "rank_key": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dianping/hot-rank-list', {'rank_key': '5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("dianping/hot-rank-list", {
  "rank_key": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "dianping/hot-rank-list", sandbase.Params{
	"rank_key": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d",
})
```

Same call via the path form: `POST /v1/api/dianping/hot-rank-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rank_key` | string | yes | Which hot ranking: the rank_key from shop_detail or hot_rank_areas, a key of 16 to 128 letters and digits, or a ranking link containing rankKey=. Other forms are rejected before any charge.  |
| `page_token` | string |  | Page token for hot_rank_list, the only paged action. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same rank_key. Each page holds 18 shops and…  |

## Details

This endpoint returns shops listed on a specific Dianping hot ranking leaderboard in numerical rank order. Each record includes the shop identifier, ranking position, star ratings, average spend, categories, and bookmark counts. Requests require a ranking key or a direct ranking link.

### Use cases

- Track top-performing restaurants and venues across specific city districts or neighborhoods.
- Monitor competitor positions and check-in volume labels on local popularity boards.
- Gather average spend, review scores, and bookmark metrics for regional market research.
- Extract trending dining spots to populate local travel guides and discovery applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dianping/hot-rank-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"rank_key": "5bbf3e2e3e28991f39078736bbf9647bf3fea9d10f7865e48494b1e037872f0d"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `rank_key` | string | Yes | Which hot ranking: the rank_key from shop_detail or hot_rank_areas, a key of 16 to 128 letters and digits, or a ranking link containing rankKey=. Other forms are rejected before any charge. |
| `page_token` | string | No | Page token for hot_rank_list, the only paged action. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the same rank_key. Each page holds 18 shops and counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "hot_rank_list",
  "count": 18,
  "next_page_token": "pt1.Gjxb9iCScYEYMHWPXfxSGsJYTynWY2UA3BatJlzvBz4l8UnJFKimXc-IQKAbLfSeQ-y1gZ17quY2vFfK6ALcUX8kGcmj-UTKJai6Jrb20qzBwwYAMwGu54-gZ5DY3Nm5DF03DP1jJKEuMCCZ0ux76mMJP...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "dianping",
  "results": [
    {
      "avg_price": 83,
      "bookmark_count": 109556,
      "category": "重庆火锅",
      "collected_at": "2026-12-27T08:38:51+00:00",
      "currency": "CNY",
      "image_url": "https://img.meituan.net/content/643123403dfe6c971c2840d02962b36c147105.jpg%40200w_200h_0e_1l_100q",
      "is_closed": false,
      "neighborhood": "东中街",
      "platform": "dianping",
      "rank": 1,
      "rank_basis_label": "近7日800+人打卡",
      "rating": 4.7,
      "rating_scale": 5,
      "recommend_reasons": [
        "菜品丰富 环境舒适 服务态度好 性价比高"
      ],
      "shop_id": "1017683353",
      "shop_name": "萍姐火锅·公路夜市（中街大悦城店）",
      "shop_url": "https://www.dianping.com/shop/1017683353",
      "star_rating": 4.5
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].shop_id` | Unique identifier for the shop on Dianping. |
| `results[].shop_name` | Full business name, including the branch location. |
| `results[].rank` | Numerical position of the shop on the leaderboard. |
| `results[].rating` | Overall customer rating score. |
| `results[].avg_price` | Average expenditure per person in Chinese Yuan (CNY). |
| `results[].rank_basis_label` | Text explaining the metric behind the rank, such as recent check-in counts. |
| `results[].bookmark_count` | Total count of user bookmarks for the venue. |
| `results[].recommend_reasons[]` | User-generated highlights or popular dish mentions. |
| `next_page_token` | Cursor token passed into subsequent requests to retrieve the following page. |

### Notes

- The rank_key parameter accepts a 16-to-128 character identifier or a full ranking URL containing rankKey=.
- Each page yields up to 18 shops, with complete rankings typically containing around 100 shops.
- For subsequent pages, provide the next_page_token value as the page_token parameter alongside the original rank_key.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/dianping/hot-rank-list.json`](../../../catalog/models/dianping/hot-rank-list.json) · Store page: https://www.sandbase.ai/model/dianping/hot-rank-list
