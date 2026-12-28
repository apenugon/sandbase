# Naver Place Detail API: pricing, parameters and code examples

`naver/place-detail` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fplace-detail#inspect)

**Price:** about $0.01 per call · **Modes:** sync

After place_search, or with an id from a pcmap.place.naver.com / m.place.naver.com / map.naver.com/p/entry/place URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/place-detail", "place_id": "1501340733"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/place-detail', {'place_id': '1501340733'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/place-detail", {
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
	result, err := c.Run(ctx, "naver/place-detail", sandbase.Params{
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

Same call via the path form: `POST /v1/api/naver/place-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A Naver Place URL instead of place_id: pcmap.place.naver.com/{type}/{id}/..., m.place.naver.com/{type}/{id}/..., map.naver.com/p/entry/place/{id}.  |
| `place_id` | string |  | Naver Place business id (e.g. 1501340733). Pattern: ^[0-9]{1,20}$.  |

## Details

The Naver Place Detail API retrieves complete profile information for a single location on Naver Maps, including addresses, operating hours, menus, contact links, coordinates, and aggregate review counts. It accepts either a numeric Naver Place business ID or a direct place URL from pcmap, mobile, or entry domains.

### Use cases

- Displaying up-to-date business hours and break times on a restaurant directory.
- Importing restaurant menu items, descriptions, and current prices into a food delivery database.
- Extracting geographic coordinates, parking details, and walking directions for mapping applications.
- Tracking visitor rating scores and total review counts across competitor retail locations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/place-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": "1501340733"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `place_id` | string | No | Naver Place business id (e.g. 1501340733). Pattern: ^[0-9]{1,20}$. |
| `url` | string | No | A Naver Place URL instead of place_id: pcmap.place.naver.com/{type}/{id}/..., m.place.naver.com/{type}/{id}/..., map.naver.com/p/entry/place/{id}. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "서울 강남구 역삼동 697-44",
  "blog_cafe_reviews_total": 489,
  "booking": {
    "booking_business_id": "1174717",
    "business_type_id": "6",
    "display_name": "방문",
    "url": "https://m.booking.naver.com/booking/6/bizes/1174717"
  },
  "business_hours": {
    "days": [
      {
        "break_hours": [],
        "close": "24:00",
        "day": "일",
        "description": null,
        "ends_next_day": false,
        "open": "16:00"
      }
    ],
    "status": "영업 종료",
    "status_description": "16:00에 영업 시작"
  },
  "business_type": "restaurant",
  "category": "돼지고기구이",
  "category_code": "1005869",
  "category_codes": [
    "220036"
  ],
  "conveniences": [
    "예약"
  ],
  "coordinate": {
    "x": "127.0464721",
    "y": "37.5050474"
  },
  "description": "'솜씨는 올리고, 거품은 확 줄였다!'\n\n가장 맛있는 고기를 부담 없이 즐기는 일상 외식 참숯 생고기, 생활생돈입니다.\n\n부산에서 사랑받아온 생활생돈이 드디어 서울에 상륙했습니다!\n\n생활생돈 선릉본점에서 참숯으로 구워 더욱 맛있게 즐기는 생고기를 만나보세요.\n\n선릉역 직장인들의 삼...",
  "directions": "선릉역 5번 출구에서 200m, 도보로 3분 거리에 위치하고 있습니다.",
  "homepage": "https://www.instagram.com/daily.oo.meat/",
  "image_count": 22,
  "images": [
    {
      "height": 1000,
      "url": "https://ldb-phinf.pstatic.net/20261127_1/1795745713175pupck_JPEG/KakaoTalk_20261127_095902851_13.jpg",
      "width": 1500
    }
  ],
  "keywords": [
    "선릉삼겹살"
  ],
  "links": [
    {
      "is_dead": false,
      "landing_url": "https://www.instagram.com/daily.oo.meat/",
      "type": "인스타그램",
      "url": "https://www.instagram.com/daily.oo.meat/"
    }
  ],
  "menu_images": [
    "https://ldb-phinf.pstatic.net/20251231_2/1767167345389JfD6M_JPEG/1000019834.jpg"
  ],
  "menus": {
    "categories": [
      {
        "id": "recommend",
        "item_ids": [
          "zfwjHNfg76NH8LF7kdcC"
        ],
        "kind": "recommend",
        "name": "추천 메뉴"
      }
    ],
    "count": 19,
    "course_count": 0,
    "items": [
      {
        "description": null,
        "has_image": false,
        "id": "TrnJmLpTqRDqrdmwBQnJ",
        "is_set_menu": false,
        "name": "(점심특선)제육볶음+된장찌개",
        "price": "10,000원",
        "price_type": "fixed",
        "type": "normal"
      }
    ],
    "updated_at": "26.10.02"
  },
  "name": "생활생돈 선릉본점",
  "new_opening": false,
  "observed_at_ms": 1798333145030,
  "parking": {
    "description": "건물 주차장 이용 가능, 2시간 주차 지원",
    "extra_fee": null,
    "is_free": true,
    "normal_fee": null
  },
  "phone": null,
  "place_id": "1501340733",
  "region_code": "09680101",
  "related_links": [
    {
      "name": "식신",
      "url": "https://www.siksinhot.com/P/1708377"
    }
  ],
  "road_address": "서울 강남구 테헤란로51길 16 지상1층",
  "source_url": "https://pcmap.place.naver.com/restaurant/1501340733/home",
  "static_map_url": "https://simg.pstatic.net/static.map/v2/map/staticmap.bin?center=127.0464721%2C37.5050474&level=16&dataversion=179.054&caller=naver_mstore&markers=pos%3A127.0...",
  "url": "https://pcmap.place.naver.com/restaurant/1501340733/home",
  "virtual_phone": "0507-1471-9236",
  "visitor_review_media_total": 955,
  "visitor_reviews_score": 4.97,
  "visitor_reviews_text_total": 755,
  "visitor_reviews_total": 825
}
```

### Response fields

| Field | Meaning |
|---|---|
| `place_id` | The numeric identifier assigned to the business location on Naver Place. |
| `coordinate.x` | The longitude coordinate of the place as a string in WGS84 format. |
| `coordinate.y` | The latitude coordinate of the place as a string in WGS84 format. |
| `business_hours.days[].break_hours` | An array of operational breaks for that day with start and end times in 24-hour HH:mm format. |
| `parking.is_free` | Boolean indicating whether free on-site or supported parking is available. |
| `menus.items[].price` | The item price formatted as a string including currency units (e.g., '10,000원'). |
| `visitor_reviews_score` | The aggregate visitor review score as a decimal float out of 5.0. |
| `visitor_reviews_total` | The total number of registered visitor reviews for the place. |
| `booking.url` | The direct web link for making a reservation through Naver Booking. |

### Notes

- Provide either `place_id` (a 1 to 20 digit numeric string) or a supported Naver Place URL under `pcmap.place.naver.com`, `m.place.naver.com`, or `map.naver.com/p/entry/place`.
- To read individual user feedback rather than total counts, use [naver/place-visitor-reviews](/apis/naver/place-visitor-reviews).
- For the complete image gallery beyond the sample images in this response, query [naver/place-photos](/apis/naver/place-photos).
- Data comes from Naver Place and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/place-detail.json`](../../../catalog/models/naver/place-detail.json) · Store page: https://www.sandbase.ai/model/naver/place-detail
