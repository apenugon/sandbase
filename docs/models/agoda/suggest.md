# Agoda Suggest API: pricing, parameters and code examples

`agoda/suggest` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/agoda.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=agoda%2Fsuggest#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Start here to turn a place or property name into Agoda ids.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=agoda%2Fsuggest#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=agoda%2Fsuggest#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/suggest", "query": "Landmark 81"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/suggest', {'query': 'Landmark 81'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("agoda/suggest", {
  "query": "Landmark 81"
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
	result, err := c.Run(ctx, "agoda/suggest", sandbase.Params{
		"query": "Landmark 81",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/agoda/suggest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Free text: a city, landmark, area or property name.  |
| `origin` | string |  | Traveller origin country (ISO 3166-1 alpha-2) Agoda ranks suggestions for. Default US. Pattern: ^[A-Za-z]{2}$.  |

## Details

The Agoda Suggest API returns search auto-complete results matching a free-text location or hotel query, including cities, landmarks, areas, and individual properties alongside their internal Agoda identifiers. It requires a search query string and accepts an optional ISO country code to rank suggestions by the traveler's origin.

### Use cases

- Build auto-complete search inputs for booking interfaces and travel planning apps.
- Resolve hotel or resort names to Agoda property IDs to fetch detailed room lists or reviews.
- Look up city and landmark IDs from plain-text destination names to run availability searches.
- Tailor destination search suggestions to match user expectations based on their country of origin.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/suggest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Landmark 81"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `origin` | string | No | Traveller origin country (ISO 3166-1 alpha-2) Agoda ranks suggestions for. Default US. Pattern: ^[A-Za-z]{2}$. |
| `query` | string | Yes | Free text: a city, landmark, area or property name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 6,
  "observed_at_ms": 1797150516442,
  "origin": "US",
  "query": "Landmark 81",
  "results": [
    {
      "category": "Property",
      "city_id": 13170,
      "city_name": "Ho Chi Minh City",
      "country_code": "VN",
      "country_id": 38,
      "geo_hierarchy": "Ho Chi Minh City, Vietnam",
      "image_url": "https://pix6.agoda.net/hotelImages/66755965/0/6faabac7d309bb42890b75c0015dde02.jpg?ce=0",
      "is_property": true,
      "kind": "property",
      "name": "Landmark 81 & Vinhomes - ZEN Saigon Citypoint",
      "object_id": 66755965,
      "object_type_id": 32,
      "page_type_id": 103,
      "property_count": null,
      "search_type": 4,
      "search_url": "https://www.agoda.com/search?city=13170&hotel=66755965&selectedproperty=66755965"
    }
  ],
  "source_url": "https://www.agoda.com/api/cronos/search/GetUnifiedSuggestResult/3/1/1/0/en-us/?searchText=Landmark%2081&origin=US&cid=-1&pageTypeId=1&logTypeId=1&isHotelLand..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of suggestion objects returned in the response array. |
| `observed_at_ms` | Unix timestamp in milliseconds when the suggestion results were generated. |
| `results[].name` | Display name of the suggested property, landmark, city, or area. |
| `results[].category` | High-level entity category, such as 'Property' or 'Landmark'. |
| `results[].kind` | Normalized lower-case classification string for the match, such as 'property' or 'landmark'. |
| `results[].object_id` | Agoda identifier for the item, representing a property ID or landmark ID depending on the kind. |
| `results[].city_id` | Agoda internal integer identifier for the city where the entity is located. |
| `results[].is_property` | Boolean flag indicating whether the item is an accommodation property. |
| `results[].property_count` | Total number of accommodations near the suggested landmark or area, or null for individual properties. |
| `results[].search_url` | Agoda web URL configured to run a search for this specific item or destination. |

### Notes

- The origin parameter expects a 2-letter ISO 3166-1 alpha-2 country code (defaults to 'US') to adjust suggestion rankings.
- Property matches provide an `object_id` that can be passed directly to [agoda/property-rooms](/apis/agoda/property-rooms) and [agoda/property-reviews](/apis/agoda/property-reviews).
- Landmark and city matches yield `object_id` and `city_id` values needed to query property availability in [agoda/search](/apis/agoda/search).
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/suggest.json`](../../../catalog/models/agoda/suggest.json) · Store page: https://www.sandbase.ai/model/agoda/suggest
