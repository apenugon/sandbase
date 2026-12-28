# Craigslist Post Details API: pricing, parameters and code examples

`craigslist/posting-detail` · data API · Craigslist · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/craigslist.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=craigslist%2Fposting-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up comprehensive data for an individual Craigslist listing using its post URL or 22-character listing ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fposting-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=craigslist%2Fposting-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "craigslist/posting-detail", "url": "https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('craigslist/posting-detail', {'url': 'https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("craigslist/posting-detail", {
  "url": "https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM"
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
	result, err := c.Run(ctx, "craigslist/posting-detail", sandbase.Params{
		"url": "https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/craigslist/posting-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | For posting_detail, the Craigslist post to read: a post link (https://www.craigslist.org/view/d/<title>/<22-character ID>, or an older https://<city>.craigslist.org/…/<digits>.html link, as in the url of a search row)…  |

## Details

This endpoint returns detailed data for a single Craigslist listing, including its title, text description, price, geographic coordinates, images, and category attributes. Posts in specialized categories may contain additional fields such as housing specifications or employment terms. Requests require a full Craigslist listing URL or its 22-character post identifier.

### Use cases

- Extract structured item specifications such as vehicle make or bicycle model from classified ads.
- Track asking prices and descriptions for secondhand goods across different regional markets.
- Retrieve geographic coordinates and subarea tags to map rental listings.
- Identify whether a listing includes contact options or represents a reposted item.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/craigslist/posting-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | For posting_detail, the Craigslist post to read: a post link (https://www.craigslist.org/view/d/<title>/<22-character ID>, or an older https://<city>.craigslist.org/…/<digits>.html link, as in the url of a search row) or the post's 22-character ID. Other values are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "posting_detail",
  "platform": "craigslist",
  "results": {
    "attributes": [
      {
        "label": "bicycle type",
        "name": "bicycle_type",
        "value": "road"
      }
    ],
    "category": "bik",
    "category_id": "68",
    "category_name": "bicycles - by owner",
    "city": "newyork",
    "collected_at": "2026-12-27T08:38:12+00:00",
    "currency": "USD",
    "edited_at": "2026-11-30T18:59:48+00:00",
    "has_contact_info": true,
    "id": "7956190523",
    "image_count": 10,
    "images": [
      "https://images.craigslist.org/00h0h_z5S2OuodiU_0ww0oo_600x450.jpg"
    ],
    "is_repost": true,
    "lat": 40.7166,
    "lng": -74.0146,
    "original_posting_id": "7885237406",
    "platform": "craigslist",
    "posted_at": "2026-11-30T19:04:48+00:00",
    "price": 1400,
    "price_label": "$1,400",
    "section": "for sale",
    "subarea": "que",
    "text": "Good condition 78 Raleigh bike.  Made in England and decals show that plus original seller in PA.  One  nice touch, decal shows Raleigh home office in Nottin...",
    "title": "1978 Raleigh Competition GS",
    "url": "https://www.craigslist.org/view/d/new-york-1978-raleigh-competition-gs/vTTJq95heQdC4p2GeTGeMM",
    "uuid": "vTTJq95heQdC4p2GeTGeMM"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.title` | The headline title of the post. |
| `results.text` | The full body text of the listing. |
| `results.price` | The numeric price stated in the listing. |
| `results.price_label` | The formatted price string as displayed on the post. |
| `results.category_name` | The plain-text name of the category containing the post. |
| `results.has_contact_info` | Indicates whether the poster provided direct contact details on the platform. |
| `results.images[]` | Direct URLs to images included with the listing. |
| `results.attributes[].name` | The key name for a post attribute filled out by the poster. |
| `results.attributes[].value` | The value assigned to a specific post attribute. |
| `results.posted_at` | The ISO 8601 timestamp for when the listing first appeared. |

### Notes

- Accepts standard viewing URLs, older city-specific HTML URLs, or a raw 22-character identifier.
- Listings that have expired or are no longer active return an empty result object.
- Personal contact details are excluded from the output, but has_contact_info indicates their presence.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/craigslist/posting-detail.json`](../../../catalog/models/craigslist/posting-detail.json) · Store page: https://www.sandbase.ai/model/craigslist/posting-detail
