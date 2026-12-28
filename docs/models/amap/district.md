# AMap District API: pricing, parameters and code examples

`amap/district` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Fdistrict#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Resolve an adcode or district name to its centre and children, or fetch a district boundary.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fdistrict#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fdistrict#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/district", "keywords": "110101"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/district', {'keywords': '110101'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/district", {
  "keywords": "110101"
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
	result, err := c.Run(ctx, "amap/district", sandbase.Params{
		"keywords": "110101",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amap/district` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keywords` | string | yes | Adcode (110101) or district/city/province name (东城区, 北京市).  |
| `subdistrict` | number |  | How many levels of sub-districts to include (0 none).  |
| `include_boundary` | boolean |  | true adds the boundary polyline (extensions=all); large for provinces.  |

## Details

This API returns administrative division data for locations in China, including administrative level, geographic center coordinates, city telephone code, and optional sub-district structures or boundary polygons. It requires a search keyword containing an administrative division code (adcode) or a place name, with optional parameters to control hierarchy depth and boundary data.

### Use cases

- Resolving a Chinese administrative division code (adcode) to its standard name, administrative level, and center coordinates.
- Generating multi-level administrative selector menus by retrieving sub-districts under a province or municipality.
- Fetching boundary polygon coordinates to render district outlines on a map interface.
- Finding the official telephone area code associated with a specific city or municipal district.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/district" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keywords": "110101"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_boundary` | boolean | No | true adds the boundary polyline (extensions=all); large for provinces. |
| `keywords` | string | Yes | Adcode (110101) or district/city/province name (东城区, 北京市). |
| `subdistrict` | number | No | How many levels of sub-districts to include (0 none). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "districts": [
    {
      "adcode": "110101",
      "boundary": null,
      "center_latitude": 39.928359,
      "center_longitude": 116.416334,
      "citycode": "010",
      "level": "district",
      "name": "东城区",
      "parent_adcode": null
    }
  ],
  "keywords": "110101",
  "observed_at_ms": 1798333237862,
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/getDistrict?keywords=110101&subdistrict=0&extensions=base",
  "subdistrict": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of matching district entries returned. |
| `districts[].adcode` | Official six-digit administrative division code for the region. |
| `districts[].name` | Standard name of the administrative division. |
| `districts[].level` | Administrative classification level, such as province, city, or district. |
| `districts[].citycode` | Telephone area code assigned to the region. |
| `districts[].center_longitude` | Longitude of the administrative center in decimal degrees. |
| `districts[].center_latitude` | Latitude of the administrative center in decimal degrees. |
| `districts[].boundary` | Boundary polyline coordinates when requested via include_boundary, otherwise null. |
| `districts[].parent_adcode` | Administrative code of the parent division for flattened sub-district records, or null. |

### Notes

- The keywords parameter accepts either a six-digit adcode (such as 110101) or a Chinese region name (such as 东城区 or 北京市).
- Setting subdistrict to 1, 2, or 3 returns nested child regions flattened into the districts list, each mapped to its parent via parent_adcode.
- Setting include_boundary to true fetches geographic boundary lines, which substantially increases payload size for provinces and large cities.
- For reverse lookups from coordinates to an administrative area or street address, consider [amap/reverse-geocode](/apis/amap/reverse-geocode).
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/district.json`](../../../catalog/models/amap/district.json) · Store page: https://www.sandbase.ai/model/amap/district
