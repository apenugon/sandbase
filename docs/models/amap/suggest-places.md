# AMap Suggest Places API: pricing, parameters and code examples

`amap/suggest-places` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Fsuggest-places#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Start here to turn a place name, address or category word into POI ids and coordinates for `place_basic`, the route planners, `reverse_geocode` or `weather`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fsuggest-places#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fsuggest-places#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/suggest-places", "query": "故宫"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/suggest-places', {'query': '故宫'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/suggest-places", {
  "query": "故宫"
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
	result, err := c.Run(ctx, "amap/suggest-places", sandbase.Params{
		"query": "故宫",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amap/suggest-places` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `city` | string |  | 6-digit administrative code (adcode), e.g. 110000 Beijing, 110101 Dongcheng. Resolve with `cities` or `district`. Pattern: ^[0-9]{6}$.  |
| `query` | string | yes | Place name, address or category keyword, normally Simplified Chinese (e.g. 天安门, 停车场, 北京南站).  |

## Details

The AMap Suggest Places API returns up to approximately 10 point-of-interest (POI) suggestions and matching locations for a search term. It requires a text query—such as a place name, address, or category keyword—and a 6-digit administrative city code (adcode). Each result includes identifiers, addresses, administrative district details, and GCJ-02 coordinates.

### Use cases

- Populate autocomplete search fields with place names and addresses as users type.
- Resolve place names or street addresses into GCJ-02 latitude and longitude coordinates for map placement.
- Retrieve unique POI IDs (`poiid`) to fetch comprehensive metadata using [amap/place-basic](/apis/amap/place-basic).
- Find coordinates for category keywords like parking lots or restaurants to pass into routing APIs such as [amap/route-driving](/apis/amap/route-driving).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/suggest-places" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city": "110000", "query": "故宫"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | No | 6-digit administrative code (adcode), e.g. 110000 Beijing, 110101 Dongcheng. Resolve with `cities` or `district`. Pattern: ^[0-9]{6}$. |
| `query` | string | Yes | Place name, address or category keyword, normally Simplified Chinese (e.g. 天安门, 停车场, 北京南站). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "city": "110000",
  "count": 10,
  "observed_at_ms": 1798333407066,
  "query": "故宫",
  "source_url": "https://www.amap.com/service/poiTips?words=%E6%95%85%E5%AE%AB&city=110000",
  "suggestions": [
    {
      "adcode": "110101",
      "address": "景山前街4号",
      "category": "110201|140100",
      "datatype": "0",
      "district": "北京市东城区",
      "kind": "poi",
      "latitude": 39.917839,
      "longitude": 116.397029,
      "name": "故宫博物院",
      "poiid": "B000A8UIN8",
      "url": "https://www.amap.com/detail/B000A8UIN8"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `city` | The 6-digit administrative district code (adcode) of the city queried in the request. |
| `count` | The total number of suggestions returned in the response list. |
| `suggestions[].name` | The display name of the suggested location or point of interest. |
| `suggestions[].poiid` | The unique alphanumeric identifier assigned to the point of interest by AMap. |
| `suggestions[].address` | The detailed street address of the suggested location. |
| `suggestions[].district` | The administrative district and city name where the location resides. |
| `suggestions[].adcode` | The 6-digit administrative division code for the specific district of the place. |
| `suggestions[].latitude` | The latitude of the location expressed in the GCJ-02 coordinate system. |
| `suggestions[].longitude` | The longitude of the location expressed in the GCJ-02 coordinate system. |
| `suggestions[].category` | Numeric classification codes for the POI category, joined by pipes when multiple apply. |

### Notes

- The `city` parameter requires a valid 6-digit administrative code (adcode); you can identify codes using [amap/cities](/apis/amap/cities) or [amap/district](/apis/amap/district).
- The `query` parameter is typically submitted in Simplified Chinese and accepts specific business names, street addresses, or general category terms such as 停车场 (parking) or 餐厅 (restaurant).
- Results return up to about 10 entries in the `suggestions` array, and the endpoint does not support offset-based pagination.
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/suggest-places.json`](../../../catalog/models/amap/suggest-places.json) · Store page: https://www.sandbase.ai/model/amap/suggest-places
