# Ballotpedia Geocode Address API: pricing, parameters and code examples

`ballotpedia/geocode-address` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ballotpedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ballotpedia%2Fgeocode-address#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Start here when you have an address; every other function takes a coordinate or an id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ballotpedia%2Fgeocode-address#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ballotpedia%2Fgeocode-address#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/geocode-address", "address_param": "100 N Carroll St, Madison, WI, 53703, USA"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/geocode-address', {'address_param': '100 N Carroll St, Madison, WI, 53703, USA'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ballotpedia/geocode-address", {
  "address_param": "100 N Carroll St, Madison, WI, 53703, USA"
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
	result, err := c.Run(ctx, "ballotpedia/geocode-address", sandbase.Params{
		"address_param": "100 N Carroll St, Madison, WI, 53703, USA",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ballotpedia/geocode-address` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `address_param` | string | yes | US street address, e.g. "100 N Carroll St, Madison, WI 53703".  |

## Details

This API resolves a US street address to geographic coordinates (latitude and longitude) using address autocomplete and geocoding. It takes a single US address string parameter and returns the matched coordinates along with address suggestions. Use this endpoint as the entry point to obtain coordinates needed for coordinate-based election and district lookups.

### Use cases

- Convert a user's street address into coordinates to query their voting districts.
- Standardize user-submitted US address strings using the matched address suggestions.
- Acquire latitude and longitude pairs to locate local representatives for constituents.
- Validate whether a given address produces a known geographic match before processing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/geocode-address" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "100 N Carroll St, Madison, WI, 53703, USA"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | US street address, e.g. "100 N Carroll St, Madison, WI 53703". |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "100 N Carroll St, Madison, WI, 53703, USA",
  "data_source": "Esri",
  "lat": 43.07545298388,
  "long": -89.388080960786,
  "observed_at_ms": 1797167733551,
  "query": "100 N Carroll St, Madison, WI, 53703, USA",
  "suggestions": [
    "100 N Carroll St, Madison, WI, 53703, USA"
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `address` | The normalized, matched street address string. |
| `data_source` | The underlying geocoding data provider used for the match. |
| `lat` | The latitude of the resolved address in decimal degrees. |
| `long` | The longitude of the resolved address in decimal degrees. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the address was evaluated. |
| `query` | The original address string provided in the request. |
| `suggestions[]` | A list of candidate address string matches found during autocomplete lookup. |

### Notes

- This endpoint only supports US addresses.
- If an address yields no candidate matches, the API returns a not_found response.
- Pass the resulting `lat` and `long` coordinates into [ballotpedia/districts-for-coordinate](/apis/ballotpedia/districts-for-coordinate) or [ballotpedia/officeholders-for-coordinate](/apis/ballotpedia/officeholders-for-coordinate) to retrieve political representation data.
- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/geocode-address.json`](../../../catalog/models/ballotpedia/geocode-address.json) · Store page: https://www.sandbase.ai/model/ballotpedia/geocode-address
