# Influencers.club Dictionary Audience Locations API: pricing, parameters and code examples

`influencers-club/dictionary-audience-locations` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/influencers-club.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=influencers-club%2Fdictionary-audience-locations#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Audience Locations.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-locations#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=influencers-club%2Fdictionary-audience-locations#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-locations"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-audience-locations', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("influencers-club/dictionary-audience-locations", {});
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
	result, err := c.Run(ctx, "influencers-club/dictionary-audience-locations", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-audience-locations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

The Audience Locations API returns a list of geographic entities used to filter creator audience demographics, such as countries and states. It accepts an optional text search term and an offset number for pagination. You can use it to map standardized location names and administrative types into creator search queries.

### Use cases

- Populate geographic autocomplete dropdowns for influencer audience targeting filters.
- Validate audience location search terms against supported country and state taxonomies.
- Map user-entered location queries to valid geographical boundaries before querying creator databases.
- Audit available regional targeting options across countries and sub-national administrative divisions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-audience-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `search` | string | No | Search. |
| `offset` | number | No | Offset. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "name": "United States",
    "type": "country"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | The root array containing matching audience location records. |
| `[].name` | The name of the geographic location, such as a country or state. |
| `[].type` | The administrative classification level of the location, such as 'country' or 'state'. |

### Notes

- Pagination is handled manually via the numeric 'offset' query parameter.
- The 'search' parameter accepts plain text strings to filter locations by name.
- An empty JSON object can be submitted in the request to fetch the default initial list of audience locations.
- For creator-specific geographic filters rather than audience demographics, see [influencers-club/dictionary-locations](/apis/influencers-club/dictionary-locations).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-audience-locations.json`](../../../catalog/models/influencers-club/dictionary-audience-locations.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-audience-locations
