# AMap API: 10 endpoints with pricing and code examples

Call 10 AMap endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`amap/cities`](../models/amap/cities.md) | Discover the adcode of a province or city before calling `suggest_places`, `weather`, `district` or `route_transit`. | about $0.01 per call |
| [`amap/district`](../models/amap/district.md) | Resolve an adcode or district name to its centre and children, or fetch a district boundary. | about $0.01 per call |
| [`amap/place-basic`](../models/amap/place-basic.md) | Validate or resolve POI ids obtained from `suggest_places`, `reverse_geocode` or a pasted amap.com/detail/{poiid} URL. | about $0.01 per call |
| [`amap/reverse-geocode`](../models/amap/reverse-geocode.md) | Find the administrative area and city adcode of a coordinate (needed by `weather` and `route_transit`), or the nearest named place. | about $0.01 per call |
| [`amap/route-cycling`](../models/amap/route-cycling.md) | Bicycle or e-bike routing inside mainland China. | about $0.01 per call |
| [`amap/route-driving`](../models/amap/route-driving.md) | Car routing inside mainland China with live traffic. | about $0.01 per call |
| [`amap/route-transit`](../models/amap/route-transit.md) | Bus and metro routing inside mainland China, within one city or between nearby cities. | about $0.01 per call |
| [`amap/route-walking`](../models/amap/route-walking.md) | Pedestrian routing inside mainland China, e.g. | about $0.01 per call |
| [`amap/suggest-places`](../models/amap/suggest-places.md) | Start here to turn a place name, address or category word into POI ids and coordinates for `place_basic`, the route planners,… | about $0.01 per call |
| [`amap/weather`](../models/amap/weather.md) | Weather for a city or district adcode (from `cities`, `district` or `reverse_geocode`). | about $0.01 per call |

## Quick start

[Preview `amap/cities` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=amap%2Fcities) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/cities"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
