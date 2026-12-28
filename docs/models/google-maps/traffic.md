# Google Maps Traffic Incidents API: pricing, parameters and code examples

`google-maps/traffic` · data API · Google Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-maps%2Ftraffic#inspect)

**Price:** $0.01 per call · **Modes:** sync

List real-time road incidents such as crashes, road closures, and construction zones within a specified geographic bounding box on Google Maps.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Ftraffic#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Ftraffic#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/traffic", "bbox": "40.79,-74.03,40.70,-73.93"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-maps/traffic', {'bbox': '40.79,-74.03,40.70,-73.93'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-maps/traffic", {
  "bbox": "40.79,-74.03,40.70,-73.93"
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
	result, err := c.Run(ctx, "google-maps/traffic", sandbase.Params{
		"bbox": "40.79,-74.03,40.70,-73.93",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-maps/traffic` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Parameter defines the country to use for the Google Maps search. It's a two-letter country code. (e.g., us (default) for the United States, uk for United Kingdom, or fr for France) Head to the [Google countries…  |
| `hl` | string |  | Parameter defines the language of the traffic incidents. It's a two-letter language code. (e.g., en (default) for English, de for German, or ja for Japanese). Head to the [Google languages…  |
| `bbox` | string | yes | Parameter defines the area to get traffic incidents for. The value consists of latitude/longitude pairs: the first pair marks the top left corner and the second pair marks the bottom right corner of the map area box.…  |
| `zoom` | string |  | Parameter defines the zoom level of the map to get traffic incidents at, from 10 to 21. It defaults to 16. Like on Google Maps, more incidents are shown at higher zoom levels: a long road closure or construction zone…  |

## Details

This endpoint returns active traffic incidents, hazard locations, and closure notices across a defined map area. It requires a bounding box composed of top-left and bottom-right latitude and longitude coordinates. Users can adjust the map zoom level, language, and regional domain to control detail density.

### Use cases

- Alert logistics dispatchers to active crashes and closed streets along scheduled delivery routes.
- Display real-time road hazards and construction closures on custom mapping dashboards.
- Feed live street blockage data into municipal transit rerouting tools.
- Track recurring road construction zones to forecast regional transit delays.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-maps/traffic" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbox": "40.79,-74.03,40.70,-73.93"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbox` | string | Yes | Parameter defines the area to get traffic incidents for. The value consists of latitude/longitude pairs: the first pair marks the top left corner and the second pair marks the bottom right corner of the map area box. It has to be constructed in the next sequence: latitude_tl + , + longitude_tl + , + latitude_br + , + longitude_br This will form a string that looks like this: e.g. 47.68,-122.42,47.58,-122.27 (Seattle, WA). |
| `gl` | string | No | Parameter defines the country to use for the Google Maps search. It's a two-letter country code. (e.g., us (default) for the United States, uk for United Kingdom, or fr for France) Head to the [Google countries page](https://serpapi.com/google-countries) for a full list of supported Google countries. |
| `hl` | string | No | Parameter defines the language of the traffic incidents. It's a two-letter language code. (e.g., en (default) for English, de for German, or ja for Japanese). Head to the [Google languages page](https://serpapi.com/google-languages) for a full list of supported Google languages. |
| `zoom` | string | No | Parameter defines the zoom level of the map to get traffic incidents at, from 10 to 21. It defaults to 16. Like on Google Maps, more incidents are shown at higher zoom levels: a long road closure or construction zone is marked several times along the road, and nearby incidents are only shown when zoomed in. **Large areas need a lower zoom: an area can span up to 1024 map tiles of 256 pixels at the chosen zoom.** |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "search_metadata": {
    "created_at": "2026-12-27 18:33:37 UTC",
    "google_maps_traffic_url": "https://www.google.com/maps/@40.745,-73.98,16z/data=!5m1!1e1?hl=en&gl=us",
    "id": "6b315a0128b111a423019b68",
    "json_endpoint": "https://serpapi.com/searches/dLQ5nFnNrhb1gSSeV6xzJ9wCZgYFlnFvPE7OcqQ3ZpQ/6b315a0128b111a423019b68.json",
    "markdown_endpoint": "https://serpapi.com/searches/dLQ5nFnNrhb1gSSeV6xzJ9wCZgYFlnFvPE7OcqQ3ZpQ/6b315a0128b111a423019b68.md",
    "prettify_html_file": "https://serpapi.com/searches/dLQ5nFnNrhb1gSSeV6xzJ9wCZgYFlnFvPE7OcqQ3ZpQ/6b315a0128b111a423019b68.prettify",
    "processed_at": "2026-12-27 18:33:37 UTC",
    "raw_html_file": "https://serpapi.com/searches/dLQ5nFnNrhb1gSSeV6xzJ9wCZgYFlnFvPE7OcqQ3ZpQ/6b315a0128b111a423019b68.html",
    "status": "Success",
    "total_time_taken": 0.42
  },
  "search_parameters": {
    "bbox": "40.79,-74.03,40.70,-73.93",
    "engine": "google_maps_traffic",
    "gl": "us",
    "hl": "en",
    "zoom": "16"
  },
  "traffic_incidents": [
    {
      "description": "Crash on 9th Ave",
      "gps_coordinates": {
        "latitude": 40.7651202,
        "longitude": -73.987813
      },
      "incident_id": "5246532118065971201",
      "last_updated": "2026-12-27T18:32:08Z",
      "position": 1,
      "title": "Crash",
      "type": "crash"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `traffic_incidents[].incident_id` | Unique identifier assigned by Google Maps to the traffic incident. |
| `traffic_incidents[].title` | Short summary title of the event, such as Crash or Road closed. |
| `traffic_incidents[].type` | Categorical code representing the incident classification. |
| `traffic_incidents[].description` | Text summary detailing the specific roadway or street impacted. |
| `traffic_incidents[].details[]` | Additional schedule notes or closure timeline strings associated with the disruption. |
| `traffic_incidents[].gps_coordinates.latitude` | Latitude coordinate of the incident location. |
| `traffic_incidents[].gps_coordinates.longitude` | Longitude coordinate of the incident location. |
| `traffic_incidents[].last_updated` | UTC timestamp showing when the incident details were most recently verified. |

### Notes

- The bbox parameter must follow the exact sequence of top-left latitude, top-left longitude, bottom-right latitude, and bottom-right longitude separated by commas.
- Higher zoom levels reveal localized hazards and repeated markers along long closures, while lower zoom levels accommodate wider areas.
- A single query area cannot span more than 1024 map tiles of 256 pixels at the chosen zoom level.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-maps/traffic.json`](../../../catalog/models/google-maps/traffic.json) · Store page: https://www.sandbase.ai/model/google-maps/traffic
