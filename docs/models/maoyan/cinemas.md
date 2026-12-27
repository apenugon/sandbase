# Maoyan City Cinemas API: pricing, parameters and code examples

`maoyan/cinemas` · data API · Maoyan · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/maoyan.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=maoyan%2Fcinemas#inspect)

**Price:** from $0.045 per run, depending on parameters · **Modes:** sync

List cinemas in a specific city with ticketing policies, minimum prices, and location details using a city ID. Filter results by brand, district, shopping area, hall type, service, or subway location.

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
  -d '{"model": "maoyan/cinemas", "city_id": "1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('maoyan/cinemas', {'city_id': '1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("maoyan/cinemas", {
  "city_id": "1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "maoyan/cinemas", sandbase.Params{
	"city_id": "1",
})
```

Same call via the path form: `POST /v1/api/maoyan/cinemas` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `area_id` | string |  | Optional: a business area, given together with its district_id; the areas sit inside each district; pass the ID of an area inside an entry of districts from cinema_filters, or from movie_cinema_filters when listing…  |
| `city_id` | string | yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu.  |
| `brand_id` | string |  | Optional: a cinema brand; pass the ID of an entry in brands from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |
| `service_id` | string |  | Optional: a cinema service such as refunds or exchanges; pass the ID of an entry in services from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `district_id` | string |  | Optional: a district; pass the ID of an entry in districts from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `hall_type_id` | string |  | Optional: a special hall such as IMAX; pass the ID of an entry in hall_types from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `subway_line_id` | string |  | Optional: a subway line; pass the ID of an entry in subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned.  |
| `subway_station_id` | string |  | Optional: a subway station, given together with its subway_line_id; pass the ID of a station inside an entry of subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only…  |

## Details

This endpoint returns a ranked list of cinemas located in a selected city, providing details such as address, lowest upcoming ticket price, available hall types, and refund policies. It requires a valid Maoyan city ID. Optional filters allow narrowing down cinemas by specific geographic areas, subway lines, cinema brands, or special hall formats.

### Use cases

- Find cinemas within a specific city district that offer IMAX or Dolby Atmos halls.
- Identify movie theaters located near specific subway stations for transit-friendly screenings.
- Compare lowest available ticket prices across cinema brands in a metropolitan area.
- Filter local cinemas that support ticket refunds and exchanges.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/maoyan/cinemas" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": "1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city_id` | string | Yes | A Maoyan city ID, a digit string: the id on cities rows, such as 1 for Beijing, 10 for Shanghai or 59 for Chengdu. |
| `area_id` | string | No | Optional: a business area, given together with its district_id; the areas sit inside each district; pass the ID of an area inside an entry of districts from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `brand_id` | string | No | Optional: a cinema brand; pass the ID of an entry in brands from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `district_id` | string | No | Optional: a district; pass the ID of an entry in districts from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `hall_type_id` | string | No | Optional: a special hall such as IMAX; pass the ID of an entry in hall_types from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. Pages hold 100 cinemas. |
| `service_id` | string | No | Optional: a cinema service such as refunds or exchanges; pass the ID of an entry in services from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `subway_line_id` | string | No | Optional: a subway line; pass the ID of an entry in subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |
| `subway_station_id` | string | No | Optional: a subway station, given together with its subway_line_id; pass the ID of a station inside an entry of subway_lines from cinema_filters, or from movie_cinema_filters when listing cinemas for a film. Only matching cinemas are returned. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cinemas",
  "count": 100,
  "next_page_token": "pt1.sMkoBTswRGjzRIuFLEEJu-selmjDaDqAhy7YtZhMo8FF1HUn1dKDz0ss8s-KyujIe8n1-qQxTLYUh7aQGiZ0lp2x7_UjwK_u8ivBtcwTyL_rLiF9MiIkL5SDTTkAT9P-IMNWh_KDwiGx1uGAFpsmu-Hkg...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "maoyan",
  "results": [
    {
      "address": "西城区煤市街廊房头条交叉口东北角北京坊东区B1-B2层",
      "city_id": "1",
      "city_name": "北京",
      "collected_at": "2026-12-27T08:41:07+00:00",
      "currency": "CNY",
      "hall_types": [
        "杜比全景声厅"
      ],
      "has_snacks": true,
      "id": "17023",
      "is_exchangeable": true,
      "is_on_sale": true,
      "is_refundable": true,
      "meituan_poi_id": "150609037",
      "member_card_label": "影城卡",
      "name": "保利国际影城（北京天安门CINITY店）",
      "platform": "maoyan",
      "price_min": 35,
      "promotion_labels": [
        "开卡特惠，首单1张票最高立减7.1元"
      ],
      "rank": 1,
      "total_count": 323,
      "url": "https://m.maoyan.com/shows/17023"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier of the cinema on Maoyan. |
| `results[].name` | The official name of the cinema. |
| `results[].address` | The street address and floor location of the cinema. |
| `results[].price_min` | The lowest listed ticket price in Chinese yuan across upcoming dates. |
| `results[].hall_types[]` | Special screening halls and audio formats available at the theater, such as 4K or Dolby Atmos. |
| `results[].is_refundable` | Whether the cinema supports ticket refunds. |
| `results[].is_exchangeable` | Whether the cinema allows ticket exchanges. |
| `results[].total_count` | The total number of cinemas matching the query criteria in the city. |
| `next_page_token` | The cursor string passed back as page_token to retrieve the next set of results. |

### Notes

- Results return up to 100 cinemas per page sorted in a fixed ranking order.
- To retrieve subsequent pages, supply next_page_token as the page_token query parameter without altering other filter inputs.
- Filtering by area_id requires district_id, and filtering by subway_station_id requires subway_line_id.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/maoyan/cinemas.json`](../../../catalog/models/maoyan/cinemas.json) · Store page: https://www.sandbase.ai/model/maoyan/cinemas
