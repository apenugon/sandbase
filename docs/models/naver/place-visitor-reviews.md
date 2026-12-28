# Naver Place Visitor Reviews API: pricing, parameters and code examples

`naver/place-visitor-reviews` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fplace-visitor-reviews#inspect)

**Price:** about $0.01 per call · **Modes:** sync

The review feed of one place.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-visitor-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-visitor-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/place-visitor-reviews", "place_id": "1501340733"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/place-visitor-reviews', {'place_id': '1501340733'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/place-visitor-reviews", {
  "place_id": "1501340733"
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
	result, err := c.Run(ctx, "naver/place-visitor-reviews", sandbase.Params{
		"place_id": "1501340733",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/place-visitor-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A Naver Place URL instead of place_id.  |
| `size` | number |  | Reviews per page (the page loads 10).  |
| `place_id` | string |  | Naver Place business id. Pattern: ^[0-9]{1,20}$.  |
| `continuation` | string |  | next_cursor from the previous page. Cursors are bound to the request that produced them: resend the same place_id, business_type and size.  |
| `business_type` | string |  | Place vertical (place works for every business; restaurant, cafe ... as the page uses). Pattern: ^[a-z]{1,30}$.  |

## Details

Returns receipt-verified visitor reviews for a Naver Place ordered from newest to oldest. Each review includes the star rating, text body, visit timestamps, author profile, attached media, voted keyword tags, and business owner replies. Requests require either a numeric Naver Place ID or a full Place URL.

### Use cases

- Monitor customer sentiment and track recent visitor feedback for a specific venue.
- Verify customer dining trends through tagged menu items and voted keyword badges.
- Track store management responsiveness by analyzing business owner review replies.
- Audit repeat visitation rates using visitor check-in counts and visit category codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/place-visitor-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": "1501340733"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_type` | string | No | Place vertical (place works for every business; restaurant, cafe ... as the page uses). Pattern: ^[a-z]{1,30}$. |
| `continuation` | string | No | next_cursor from the previous page. Cursors are bound to the request that produced them: resend the same place_id, business_type and size. |
| `place_id` | string | No | Naver Place business id. Pattern: ^[0-9]{1,20}$. |
| `size` | number | No | Reviews per page (the page loads 10). |
| `url` | string | No | A Naver Place URL instead of place_id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_type": "place",
  "count": 10,
  "next_cursor": "dm5Od0ZXelRWMjdrcWhMZERxaVd0YWsxWjFoeDdRSElEc1BGZUhTRHRlSDB3bDFkWG9SK3FRWlAxRHh1TFZNTFptbUN5cmxIcWJXR3FGdzMybjhFaGVKR2JkUDF0OTIvWllXTXllamJia05aZ3RYMzFDaFMza...",
  "observed_at_ms": 1798333144463,
  "place_id": "1501340733",
  "place_name": "생활생돈 선릉본점",
  "reviews": [
    {
      "author": {
        "avg_rating": 5,
        "from": "NAVER",
        "id": "~1~xZ82r9L927O2EFAFqqEJIA",
        "image_count": 6,
        "image_url": null,
        "nickname": "pet****",
        "review_count": 41,
        "url": "https://m.place.naver.com/my/5bc84451acd05ced685e10f9/review?v=2"
      },
      "body": "기분 좋은 참숯 불향이 가득 베어든 양념 돼지갈비 덕분에 오랜만에 포식했습니다 아이 동반 식사에도 추천하고 싶어요",
      "booking_item_name": "",
      "business_name": "생활생돈 선릉본점",
      "created": "12.27.일",
      "cursor": "c25jdXo3d2dhRk44Y2dYTHZyUDBOVnVyV1FPVjdBT3FlT2JEVzBvQWJzOExSdFZzWHV3Sit6bEN4aGhhZG5RMCtLZmQ4MDEvb09DZEttLzh4RG1aVThpZXd5VTZ3ZzNqYS9tS2ljUzJYWEV5THVxTHU1aHNFa...",
      "id": "6b30623f6a59f744910049b6",
      "item": {
        "code": null,
        "name": "차돌박이",
        "options": null
      },
      "language": "ko",
      "media": [],
      "origin_type": "영수증",
      "rating": 5,
      "reactions": {
        "counts": {
          "cool": 0,
          "fun": 0,
          "helpful": 0,
          "wannago": 0
        },
        "total": 0
      },
      "receipt_info_url": "https://m.place.naver.com/my/review/6b30623f6a59f744910049b6/paymentInfo",
      "reply": null,
      "representative_visit_datetime": "2026-12-27T00:00:00.000Z",
      "review_id": "6b30623f6a59f744910049be",
      "status": "ACTIVE",
      "tags": null,
      "view_count": 0,
      "visit_categories": [
        {
          "code": "v_no_reservation",
          "keywords": [
            {
              "code": "예약 없이 이용",
              "name": "예약 없이 이용"
            }
          ],
          "name": ""
        }
      ],
      "visit_count": 1,
      "visited": "12.27.일",
      "voted_keywords": [
        {
          "code": "store_clean",
          "icon_code": "sparkles",
          "name": "매장이 청결해요"
        }
      ]
    }
  ],
  "source_url": "https://pcmap.place.naver.com/place/1501340733/review/visitor",
  "total": 790
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | The total number of public visitor reviews available for the place. |
| `next_cursor` | Opaque pagination token to supply in the continuation field of the subsequent request. |
| `reviews[].review_id` | Unique alphanumeric identifier for the individual review. |
| `reviews[].rating` | Numerical rating given by the reviewer, typically on a 1 to 5 scale. |
| `reviews[].body` | The full text content of the visitor review. |
| `reviews[].representative_visit_datetime` | Timestamp representing the confirmed visit date in ISO 8601 UTC format. |
| `reviews[].visit_count` | Number of times this author has verified visits to this business. |
| `reviews[].author.nickname` | Partially masked display name of the review author. |
| `reviews[].voted_keywords[].name` | Label of the predefined review attribute chosen by the reviewer (e.g. friendly service or clean store). |
| `reviews[].reply.body` | Response text posted by the business owner, or null if no reply exists. |

### Notes

- Identify the target venue using either 'place_id' (1 to 20 digits) or a direct Naver Place 'url'.
- Paginate by setting 'continuation' to the 'next_cursor' value returned in the previous response, keeping 'place_id', 'business_type', and 'size' identical.
- Use 'business_type' to define the category vertical (defaults to 'place' for general venues).
- To obtain aggregate review distributions and metrics instead of the review feed, call [naver/place-review-stats](/apis/naver/place-review-stats).
- Data comes from Naver Place and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/place-visitor-reviews.json`](../../../catalog/models/naver/place-visitor-reviews.json) · Store page: https://www.sandbase.ai/model/naver/place-visitor-reviews
