# Skyscanner Place Suggestions API: pricing, parameters and code examples

`skyscanner/autocomplete` · data API · Skyscanner · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/skyscanner.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=skyscanner%2Fautocomplete#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search for Skyscanner location suggestions including airports, cities, countries, and landmarks based on a text query.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fautocomplete#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=skyscanner%2Fautocomplete#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "skyscanner/autocomplete", "q": "New York"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('skyscanner/autocomplete', {'q': 'New York'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("skyscanner/autocomplete", {
  "q": "New York"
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
	result, err := c.Run(ctx, "skyscanner/autocomplete", sandbase.Params{
		"q": "New York",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/skyscanner/autocomplete` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the search query, like the text typed in a Skyscanner search box (e.g., New York, JFK, or Barcelona). It can be up to 256 characters long.  |
| `gl` | string |  | Parameter defines the Skyscanner market (country) of the suggestions (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Skyscanner ranks its suggestions for the market. It uses…  |
| `hl` | string |  | Parameter defines the language of the suggestions (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United States).  |
| `type` | string |  | Parameter defines the Skyscanner search box to get suggestions from. Each one suggests its own kinds of places. Available options: flights (default) - Airports, cities, and countries. Their id is the departure_id or…  |

## Details

This API returns autocomplete location entries and identifiers from Skyscanner for flights, hotels, or car rentals. It requires a text query and supports optional filters for market country, language, and search vertical. Each entry provides geographic details, standard location codes, and Skyscanner entity IDs.

### Use cases

- Populate autocomplete search inputs in travel booking interfaces.
- Resolve city and airport names into Skyscanner location IDs for flight searches.
- Obtain GPS coordinates and IATA codes for global travel destinations.
- Locate valid pick-up and drop-off stations for car rental queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/skyscanner/autocomplete" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "New York"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the search query, like the text typed in a Skyscanner search box (e.g., New York, JFK, or Barcelona). It can be up to 256 characters long. |
| `gl` | string | No | Parameter defines the Skyscanner market (country) of the suggestions (e.g., us (default) for the United States, uk for the United Kingdom, or de for Germany). Skyscanner ranks its suggestions for the market. It uses uk, not gb, for the United Kingdom. |
| `hl` | string | No | Parameter defines the language of the suggestions (e.g., en-US for English (United States), de-DE for German, or ja-JP for Japanese). It defaults to the language of the market (en-US in the United States). |
| `type` | string | No | Parameter defines the Skyscanner search box to get suggestions from. Each one suggests its own kinds of places. Available options: flights (default) - Airports, cities, and countries. Their id is the departure_id or arrival_id of the [Skyscanner Flights API](https://serpapi.com/skyscanner-flights-api). hotels - Cities, districts, airports, landmarks, and hotels. Their id is the entity_id of the [Skyscanner Hotels API](https://serpapi.com/skyscanner-hotels-api). car_rental - Airports, cities, districts, and train stations to pick up a rental car. Their id is the pick_up_id or drop_off_id of the [Skyscanner Car Rental API](https://serpapi.com/skyscanner-car-rental-api). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "search_metadata": {
    "created_at": "2026-12-27 18:34:46 UTC",
    "id": "6b315a461f3d9aa75feed703",
    "json_endpoint": "https://serpapi.com/searches/XfyolZ_PehROCbQQrx_TOb7lLKS_BcE0Bwz-A6q4g2E/6b315a461f3d9aa75feed703.json",
    "markdown_endpoint": "https://serpapi.com/searches/XfyolZ_PehROCbQQrx_TOb7lLKS_BcE0Bwz-A6q4g2E/6b315a461f3d9aa75feed703.md",
    "prettify_html_file": "https://serpapi.com/searches/XfyolZ_PehROCbQQrx_TOb7lLKS_BcE0Bwz-A6q4g2E/6b315a461f3d9aa75feed703.prettify",
    "processed_at": "2026-12-27 18:34:46 UTC",
    "raw_html_file": "https://serpapi.com/searches/XfyolZ_PehROCbQQrx_TOb7lLKS_BcE0Bwz-A6q4g2E/6b315a461f3d9aa75feed703.html",
    "skyscanner_autocomplete_url": "https://www.skyscanner.com/flights",
    "status": "Success",
    "total_time_taken": 0.63
  },
  "search_parameters": {
    "engine": "skyscanner_autocomplete",
    "gl": "us",
    "hl": "en-US",
    "q": "New York",
    "type": "flights"
  },
  "suggestions": [
    {
      "code": "NYCA",
      "country": "United States",
      "country_code": "US",
      "gps_coordinates": {
        "latitude": 40.6940959901,
        "longitude": -73.9282670243
      },
      "iata_code": "NYC",
      "id": "27537542",
      "name": "New York",
      "region_code": "NY",
      "type": "city"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `suggestions[]` | List of location suggestions matching the search query. |
| `suggestions[].id` | Unique Skyscanner location identifier. |
| `suggestions[].name` | Full name of the city, airport, or landmark. |
| `suggestions[].type` | Classification of the place, such as city or airport. |
| `suggestions[].code` | Location code assigned to the place. |
| `suggestions[].iata_code` | Three-letter IATA code when available. |
| `suggestions[].country` | Country where the location resides. |
| `suggestions[].country_code` | Two-letter country code. |
| `suggestions[].gps_coordinates.latitude` | Latitude coordinate of the location. |
| `suggestions[].gps_coordinates.longitude` | Longitude coordinate of the location. |

### Notes

- The search query parameter accepts up to 256 characters.
- The market country parameter uses 'uk' rather than 'gb' for the United Kingdom.
- The type parameter alters results between flights, hotels, and car rental search locations.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/skyscanner/autocomplete.json`](../../../catalog/models/skyscanner/autocomplete.json) · Store page: https://www.sandbase.ai/model/skyscanner/autocomplete
