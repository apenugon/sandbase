# Zhuanzhuan Seller Profile API: pricing, parameters and code examples

`zhuanzhuan/seller-info` · data API · Zhuanzhuan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/zhuanzhuan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhuanzhuan%2Fseller-info#inspect)

**Price:** from $0.009 per run, depending on parameters · **Modes:** sync

Look up public profile metrics and account metadata for a Zhuanzhuan seller using a numeric seller ID or profile URL. Returns verification tags, trade volume, review counts, and recent activity status.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhuanzhuan/seller-info", "seller_id": "428519868712155904"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhuanzhuan/seller-info', {'seller_id': '428519868712155904'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("zhuanzhuan/seller-info", {
  "seller_id": "428519868712155904"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "zhuanzhuan/seller-info", sandbase.Params{
	"seller_id": "428519868712155904",
})
```

Same call via the path form: `POST /v1/api/zhuanzhuan/seller-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `seller_id` | string | yes | A numeric seller ID (the seller_id returned by item_detail and seller_items), or a seller profile link with userUid=. Other forms are rejected before any charge.  |

## Details

This endpoint returns public profile details for a Zhuanzhuan merchant or user, including account age, follower counts, trade history, and rating scores. It requires either a numeric seller ID or a profile link containing the userUid parameter. Data fields not displayed on the platform's public profile are omitted from the response.

### Use cases

- Assess seller credibility by reviewing trade volume, rating scores, and positive review counts.
- Inspect seller verification status and registration duration prior to entering agreements.
- Monitor merchant activity through platform-reported last active labels.
- Track seller catalog size and follower count shifts over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhuanzhuan/seller-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"seller_id": "428519868712155904"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `seller_id` | string | Yes | A numeric seller ID (the seller_id returned by item_detail and seller_items), or a seller profile link with userUid=. Other forms are rejected before any charge. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "seller_info",
  "platform": "zhuanzhuan",
  "results": {
    "active_label": "刚刚来过",
    "collected_at": "2026-12-27T08:47:40+00:00",
    "follower_count": 1,
    "following_count": 0,
    "is_verified": false,
    "medal_count": 0,
    "negative_review_count": 0,
    "platform": "zhuanzhuan",
    "positive_review_count": 103,
    "product_count": 87,
    "rating_score": 80,
    "registered_days": 2183,
    "seller_avatar_url": "https://pic5.zhuanstatic.com/zhuanzh/b10bb2e0-7edf-4d0b-b7f9-c2b21637eece.png",
    "seller_bio": "加入转转2183天。",
    "seller_id": "428519868712155904",
    "seller_name": "用户vAmwC8",
    "seller_url": "https://act.zhuanzhuan.com/platform/zz-platform-pages/profilePage?userUid=428519868712155904&jumpFrom=appshare",
    "trade_count": 71
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.seller_id` | Unique numeric identifier of the seller account. |
| `results.seller_name` | Public display name of the seller as rendered on the platform. |
| `results.active_label` | Platform text string describing when the seller was most recently active. |
| `results.registered_days` | Total number of days elapsed since the account was registered. |
| `results.trade_count` | Total number of completed transactions recorded on the account. |
| `results.positive_review_count` | Count of positive reviews received by the seller. |
| `results.product_count` | Total number of items listed under the seller profile. |
| `results.rating_score` | Overall performance rating score assigned by the platform. |
| `results.is_verified` | Boolean indicator showing if the seller completed official identity verification. |

### Notes

- The seller_id parameter accepts either a pure numeric string or a full profile link containing userUid=.
- Invalid input formats are rejected prior to execution.
- Attributes hidden or unpopulated on the seller's public profile are excluded from the results object.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/zhuanzhuan/seller-info.json`](../../../catalog/models/zhuanzhuan/seller-info.json) · Store page: https://www.sandbase.ai/model/zhuanzhuan/seller-info
