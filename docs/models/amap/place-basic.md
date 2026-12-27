# AMap Place Basic API: pricing, parameters and code examples

`amap/place-basic` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Fplace-basic#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Validate or resolve POI ids obtained from `suggest_places`, `reverse_geocode` or a pasted amap.com/detail/{poiid} URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/place-basic", "poiids": ["B000A8UIN8"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/place-basic', {'poiids': ['B000A8UIN8']})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amap/place-basic", {
  "poiids": [
    "B000A8UIN8"
  ]
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amap/place-basic", sandbase.Params{
	"poiids": []any{"B000A8UIN8"},
})
```

Same call via the path form: `POST /v1/api/amap/place-basic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `poiids` | array | yes | Poiids.  |

## Details

This API returns basic point of interest (POI) records, including place names, administrative division codes (adcode), and GCJ-02 coordinates. It accepts an array of up to 20 AMap POI identifiers per request. Any identifiers that do not resolve are reported in a separate list.

### Use cases

- Resolving POI identifiers obtained from [amap/suggest-places](/apis/amap/suggest-places) into geographic coordinates.
- Extracting and validating POI identifiers parsed from shared amap.com URLs.
- Retrieving administrative division codes (adcode) for known place IDs.
- Batch-verifying whether stored AMap place identifiers still exist.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/place-basic" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"poiids": ["B000A8UIN8"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `poiids` | array<string> | Yes | Poiids. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "missing": [],
  "observed_at_ms": 1798333236841,
  "places": [
    {
      "adcode": "110000",
      "latitude": 39.917839,
      "longitude": 116.397029,
      "name": "故宫博物院",
      "poiid": "B000A8UIN8",
      "url": "https://www.amap.com/detail/B000A8UIN8"
    }
  ],
  "requested": 1,
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/getPoiBasicInfo?ids=B000A8UIN8"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of successfully resolved places returned in the response. |
| `missing` | List of requested POI identifiers that could not be found. |
| `observed_at_ms` | Unix timestamp in milliseconds when the record was observed. |
| `places[]` | Array of resolved place objects matching the requested identifiers. |
| `places[].adcode` | Six-digit administrative division code where the place is located. |
| `places[].latitude` | Latitude of the place using the GCJ-02 coordinate reference system. |
| `places[].longitude` | Longitude of the place using the GCJ-02 coordinate reference system. |
| `places[].name` | Name of the point of interest. |
| `places[].poiid` | Unique AMap point of interest identifier string. |
| `places[].url` | Direct URL to the place page on amap.com. |

### Notes

- You can request up to 20 identifiers at once in the `poiids` array.
- Returned coordinates are in the GCJ-02 coordinate system.
- Extended details like opening hours, phone numbers, and user reviews are not provided by this endpoint.
- POI identifiers can be obtained beforehand using [amap/suggest-places](/apis/amap/suggest-places) or [amap/reverse-geocode](/apis/amap/reverse-geocode).
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/place-basic.json`](../../../catalog/models/amap/place-basic.json) · Store page: https://www.sandbase.ai/model/amap/place-basic
