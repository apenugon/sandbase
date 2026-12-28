# Google Maps Order Providers API: pricing, parameters and code examples

`google-maps/order-providers` · data API · Google Maps · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-maps.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-maps%2Forder-providers#inspect)

**Price:** $0.01 per call · **Modes:** sync

Get online delivery and pickup ordering options for Google Maps locations using a Knowledge Graph ID.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Forder-providers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-maps%2Forder-providers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/order-providers", "kgmid": "/g/11b72q8fvj"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-maps/order-providers', {'kgmid': '/g/11b72q8fvj'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-maps/order-providers", {
  "kgmid": "/g/11b72q8fvj"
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
	result, err := c.Run(ctx, "google-maps/order-providers", sandbase.Params{
		"kgmid": "/g/11b72q8fvj",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-maps/order-providers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `gl` | string |  | Parameter defines the country to use for the Google Maps Order Providers search. It's a two-letter country code. (e.g., us for the United States, uk for United Kingdom, or fr for France). Defaults to us. Head to the…  |
| `hl` | string |  | Parameter defines the language to use for the Google Maps Order Providers search. It's a two or three-letter language code. (e.g., en for English, es for Spanish, or fr for French), optionally followed by a two-letter…  |
| `kgmid` | string | yes | Parameter defines the Google Knowledge Graph ID of the place. It's returned as provider_id in the [local results](https://serpapi.com/maps-local-results) and [place results](https://serpapi.com/maps-place-results) of…  |

## Details

This endpoint returns online ordering options listed on Google Maps for restaurants and establishments, categorized by delivery and pickup services. Results include direct ordering links, estimated fulfillment times, service fees, and provider branding. Requests require a Google Knowledge Graph ID, with optional parameters to adjust response language and regional currency formatting.

### Use cases

- Compare delivery fees and estimated wait times across third-party ordering platforms for a specific restaurant.
- Provide users with direct links to third-party pickup and delivery storefronts.
- Track which ordering platforms are connected to competitor restaurant locations.
- Aggregate ordering service availability for local business directory profiles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-maps/order-providers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kgmid": "/g/11b72q8fvj"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `kgmid` | string | Yes | Parameter defines the Google Knowledge Graph ID of the place. It's returned as provider_id in the [local results](https://serpapi.com/maps-local-results) and [place results](https://serpapi.com/maps-place-results) of [Google Maps API](https://serpapi.com/google-maps-api), along with a ready-to-use serpapi_google_maps_order_providers_link for places with an "Order online" button. It's also the mid parameter of Google's "Order online" links (e.g., /g/11b72q8fvj in https://www.google.com/viewer/chooseprovider?mid=/g/11b72q8fvj). |
| `gl` | string | No | Parameter defines the country to use for the Google Maps Order Providers search. It's a two-letter country code. (e.g., us for the United States, uk for United Kingdom, or fr for France). Defaults to us. Head to the [Google countries page](https://serpapi.com/google-countries) for a full list of supported Google countries. The country sets the currency format of the fees (e.g., US$0.50 instead of $0.50 outside the United States). It doesn't need to match the place's location. |
| `hl` | string | No | Parameter defines the language to use for the Google Maps Order Providers search. It's a two or three-letter language code. (e.g., en for English, es for Spanish, or fr for French), optionally followed by a two-letter or three-digit region code (e.g., en-gb for British English, or es-419 for Latin American Spanish). Defaults to en. Head to the [Google languages page](https://serpapi.com/google-languages) for a full list of supported Google languages. The language applies to the text Google writes for the providers, such as delivery and pickup times and fees, and to some provider names. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "delivery_providers": [
    {
      "delivery_time": "Delivers in 18–40 min",
      "fees": [
        "Delivery fees start at $0.50"
      ],
      "link": "https://www.ubereats.com/store/fukumoto-medina/Ylbf0efwXhq2vD6nKioBRA?utm_campaign=CM2508147-search-free-nonbrand-google-pas_e_all_acq_Global&utm_medium=sear...",
      "position": 1,
      "source": "Uber Eats",
      "source_icon": "https://lh3.googleusercontent.com/sbdef/AD3YGY2WFiTsmpfXfhtGzpOwE2KMN4Oq0FoATbiZD9RDpBpt29yj1XgqqrngHAcl-npVmDsK6cUSja1d_Ys_bZV3hekr86OyBg"
    }
  ],
  "pickup_providers": [
    {
      "fees": [
        "No fee"
      ],
      "link": "https://www.ubereats.com/store/fukumoto-medina/Ylbf0efwXhq2vD6nKioBRA?diningMode=PICKUP&utm_campaign=CM2508147-search-free-nonbrand-google-pas_e_all_acq_Glob...",
      "pickup_time": "Ready in 18 min",
      "position": 1,
      "source": "Uber Eats",
      "source_icon": "https://lh3.googleusercontent.com/sbdef/AD3YGY2WFiTsmpfXfhtGzpOwE2KMN4Oq0FoATbiZD9RDpBpt29yj1XgqqrngHAcl-npVmDsK6cUSja1d_Ys_bZV3hekr86OyBg"
    }
  ],
  "place_info": {
    "data_cid": "13059930650541086236",
    "data_id": "0x8644b5aff1dac007:0xb53e31bb70bcd61c",
    "place_id": "ChIJB8Da8a-1RIYRHNa8cLsxPrU",
    "title": "Fukumoto"
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:33:36 UTC",
    "google_maps_order_providers_url": "https://www.google.com/viewer/chooseprovider?mid=/g/11b72q8fvj&hl=en&gl=us",
    "id": "6b315a0098cf65d8ce2ee787",
    "json_endpoint": "https://serpapi.com/searches/Zv82iN6Vx6R7wU3o42TFIuQsYSR5McesnCwzMT5WeIE/6b315a0098cf65d8ce2ee787.json",
    "markdown_endpoint": "https://serpapi.com/searches/Zv82iN6Vx6R7wU3o42TFIuQsYSR5McesnCwzMT5WeIE/6b315a0098cf65d8ce2ee787.md",
    "processed_at": "2026-12-27 18:33:36 UTC",
    "raw_html_file": "https://serpapi.com/searches/Zv82iN6Vx6R7wU3o42TFIuQsYSR5McesnCwzMT5WeIE/6b315a0098cf65d8ce2ee787.html",
    "status": "Success",
    "total_time_taken": 0.42
  },
  "search_parameters": {
    "engine": "google_maps_order_providers",
    "gl": "us",
    "hl": "en",
    "kgmid": "/g/11b72q8fvj"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `delivery_providers[].source` | Name of the delivery platform or service. |
| `delivery_providers[].delivery_time` | Estimated time window required to fulfill and deliver the order. |
| `delivery_providers[].fees[]` | Fee disclosures for delivery or service charges. |
| `delivery_providers[].link` | Direct URL to place an order through the provider. |
| `pickup_providers[].source` | Name of the pickup platform or service. |
| `pickup_providers[].pickup_time` | Estimated preparation time before the order is ready for collection. |
| `place_info.title` | Name of the business or venue. |
| `place_info.place_id` | Unique Google Place identifier for the location. |

### Notes

- The kgmid parameter requires a Google Knowledge Graph ID formatted as a path, such as /g/11b72q8fvj.
- The gl country code controls currency formatting for fee values, while the hl language code localizes text strings.
- Locations that do not offer online ordering through Google Maps return empty arrays for delivery and pickup providers.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-maps/order-providers.json`](../../../catalog/models/google-maps/order-providers.json) · Store page: https://www.sandbase.ai/model/google-maps/order-providers
