# IKEA Reviews API: pricing, parameters and code examples

`ikea/reviews` · data API · IKEA · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ikea.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ikea%2Freviews#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Read review excerpts embedded on an IKEA product page in any IKEA market on www.ikea.com (/{country}/{language}/ storefronts such as /us/en/, /gb/en/, /de/de/, /ae/ar/ or /jp/ja/).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ikea%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ikea%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ikea/reviews", "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ikea/reviews', {'url': 'https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ikea/reviews", {
  "url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"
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
	result, err := c.Run(ctx, "ikea/reviews", sandbase.Params{
		"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ikea/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical IKEA product URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to…  |

## Details

This API retrieves customer review excerpts displayed on a specific IKEA product page across supported regional storefronts. It accepts a canonical or regional IKEA product page URL and returns the visible review details, including author names, ratings, submission dates, and text bodies. The returned reviews often span the broader product family rather than just the targeted item variation.

### Use cases

- Display recent customer sentiment and product feedback on an internal merchandise comparison dashboard.
- Monitor average product ratings across different regional IKEA storefronts.
- Extract customer comments regarding product assembly, durability, or design updates.
- Analyze common satisfaction trends and complaints across specific IKEA furniture lines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ikea/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical IKEA product URL on www.ikea.com for a supported /{country}/{language}/ market, or the same path on a regional IKEA domain (ikea.nl/p/..., www.ikea.be/fr/p/..., ikea.de/de/de/p/...), which is normalized to www.ikea.com. No query or fragment. Pattern: ^(?:https://www\.ikea\.com/(?:ae/(?:ar/en)/at/(?:de/en)/au/en/be/(?:en/fr/nl)/bh/(?:ar/en)/ca/(?:en/fr)/ch/(?:de/en/fr/it)/cl/es/co/es/cz/(?:cs/en)/de/(?:de/en)/dk/da/ee/(?:en/et/ru)/eg/(?:ar/en)/es/(?:ca/en/es/eu/gl)/fi/(?:en/fi/sv)/fr/fr/gb/en/hr/hr/hu/hu/ie/en/il/he/in/en/it/it/jo/(?:ar/en)/jp/(?:en/ja)/kr/(?:en/ko)/kw/(?:ar/en)/lt/(?:en/lt/ru)/lv/(?:en/lv/ru)/ma/(?:ar/en/fr)/mx/(?:en/es)/my/(?:en/ms)/nl/(?:en/nl)/no/(?:en/no)/nz/en/om/(?:ar/en)/ph/en/pl/pl/pt/(?:en/pt)/qa/(?:ar/en)/ro/ro/rs/sr/sa/(?:ar/en)/se/(?:en/sv)/sg/en/si/sl/sk/sk/th/(?:en/th)/us/(?:en/es))//https://(?:www\.)?ikea\.(?:ae/at/be/bh/ca/ch/cl/co\.il/co\.jp/co\.nz/co\.th/co\.uk/com\.au/com\.co/com\.eg/com\.mx/com\.my/com\.sg/cz/de/dk/ee/eg/fi/fr/hr/hu/ie/in/it/jo/jp/kr/lt/lv/ma/mx/nl/no/om/ph/pl/pt/qa/ro/rs/sa/se/sg/si/sk/us)/(?:[a-z]{2}/){0,2})p/[a-z0-9]+(?:-[a-z0-9]+)*-s?[0-9]{8}/$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "continuation": null,
  "currency": "USD",
  "delivery_availability": null,
  "language": "en",
  "market": "US",
  "observed_at_ms": 1797167831073,
  "records": [
    {
      "author": "Angela",
      "body": "Great bookshelf in a nice medium brown color, perfect for all of my son's books and collectibles on display!",
      "published": "2026-12-12",
      "rating": 5,
      "title": "Perfect for displaying books and collectibles"
    }
  ],
  "source_url": "https://www.ikea.com/us/en/p/billy-bookcase-white-20522046/",
  "store_stock": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[]` | List of review records extracted from the product page. |
| `records[].author` | Display name or nickname of the reviewer. |
| `records[].title` | Headline or title text assigned to the review by the user. |
| `records[].body` | Full written text content of the customer review excerpt. |
| `records[].rating` | Numerical score awarded by the reviewer, expressed as an integer from 1 to 5. |
| `records[].published` | Date the review was posted, formatted as an ISO 8601 calendar date (YYYY-MM-DD). |
| `market` | Two-letter country code of the targeted storefront (such as US or DE). |
| `language` | Two-letter language code associated with the localized product page. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the data was retrieved. |
| `complete` | Boolean indicating whether the full catalog of reviews is present; false denotes an excerpted list without pagination. |

### Notes

- The input url must match a canonical IKEA product page URL format without query strings or hash fragments.
- The API does not support pagination or historical lookups, returning only the review excerpts initially embedded on the page.
- Reviews may encompass the entire product family rather than the specific item color or size selected in the URL; to check specific item options, use [ikea/variants](/apis/ikea/variants).
- Fields like delivery_availability and store_stock return null in this endpoint; use [ikea/availability](/apis/ikea/availability) to check stock levels.
- Data comes from IKEA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ikea/reviews.json`](../../../catalog/models/ikea/reviews.json) · Store page: https://www.sandbase.ai/model/ikea/reviews
