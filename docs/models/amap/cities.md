# AMap Cities API: pricing, parameters and code examples

`amap/cities` · data API · AMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/amap.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=amap%2Fcities#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Discover the adcode of a province or city before calling `suggest_places`, `weather`, `district` or `route_transit`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fcities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=amap%2Fcities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amap/cities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amap/cities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("amap/cities", {});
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
	result, err := c.Run(ctx, "amap/cities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/amap/cities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `level` | string |  | Return only provinces (incl. municipalities and SARs) or only cities.  |
| `query` | string |  | Case-insensitive match on name, label, pinyin, English name or adcode prefix (e.g. 北京, beijing, 1100). Omit for the whole list (about 380 rows).  |

## Details

This API returns a list of mainland China provinces, municipalities, and prefecture-level cities with administrative division codes (adcodes), geographic coordinates, names in Chinese and English, pinyin, and landline telephone area codes. It accepts optional filter parameters for administrative level and text search across names or codes. Sending an empty payload retrieves the complete dataset of approximately 380 divisions.

### Use cases

- Look up a region's 6-digit administrative code (adcode) by its Chinese name, English name, or pinyin.
- Populate cascading province and city dropdown menus in user interfaces.
- Retrieve center point latitude and longitude coordinates for map centering at the city or province level.
- Obtain prerequisite adcodes to target queries in downstream endpoints like weather forecasting or transit routing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amap/cities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `level` | string | No | Return only provinces (incl. municipalities and SARs) or only cities. |
| `query` | string | No | Case-insensitive match on name, label, pinyin, English name or adcode prefix (e.g. 北京, beijing, 1100). Omit for the whole list (about 380 rows). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cities": [
    {
      "adcode": "110000",
      "area_code": "010",
      "hot": true,
      "index_letter": "B",
      "label": "北京市",
      "latitude": 39.904179,
      "level": "province",
      "longitude": 116.407387,
      "name": "北京",
      "name_en": "Beijing",
      "parent_adcode": null,
      "pinyin": "BeiJingShi",
      "short": "BJ"
    }
  ],
  "count": 379,
  "observed_at_ms": 1798333236648,
  "query": null,
  "source_url": "https://amap-pc-ssr.amap.com/ssr/api/getCityList?version="
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cities[].adcode` | Six-digit administrative division code identifying the province or city. |
| `cities[].name` | Short name of the administrative division in simplified Chinese. |
| `cities[].label` | Full formal name of the administrative division in simplified Chinese, including province or city suffixes. |
| `cities[].name_en` | English name of the province or city. |
| `cities[].pinyin` | Pinyin romanization of the administrative division's full label. |
| `cities[].area_code` | Telephone landline area code, or null for province-level entries. |
| `cities[].latitude` | Latitude of the division's administrative center in the GCJ-02 coordinate system. |
| `cities[].longitude` | Longitude of the division's administrative center in the GCJ-02 coordinate system. |
| `cities[].level` | Administrative tier of the entry, such as "province". |
| `count` | Total number of administrative divisions returned in the cities array. |

### Notes

- Omitting the query parameter returns all provinces and cities without pagination.
- The query parameter performs a case-insensitive prefix and substring match against Chinese names, pinyin, English names, and numeric adcode prefixes.
- Coordinate pairs use the GCJ-02 datum standard for mainland China.
- Obtained adcodes can be passed directly into [amap/weather](/apis/amap/weather) and [amap/suggest-places](/apis/amap/suggest-places) to restrict query boundaries.
- Data comes from AMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amap/cities.json`](../../../catalog/models/amap/cities.json) · Store page: https://www.sandbase.ai/model/amap/cities
