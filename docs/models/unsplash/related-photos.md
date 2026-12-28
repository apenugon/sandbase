# Unsplash Related Photos API: pricing, parameters and code examples

`unsplash/related-photos` · data API · Unsplash · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/unsplash.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=unsplash%2Frelated-photos#inspect)

**Price:** about $0.01 per call · **Modes:** sync

More photos like a given one (id, slug or https://unsplash.com/photos/{slug} URL).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=unsplash%2Frelated-photos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=unsplash%2Frelated-photos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "unsplash/related-photos", "photo": "Ekfr1mRpo1w"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('unsplash/related-photos', {'photo': 'Ekfr1mRpo1w'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("unsplash/related-photos", {
  "photo": "Ekfr1mRpo1w"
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
	result, err := c.Run(ctx, "unsplash/related-photos", sandbase.Params{
		"photo": "Ekfr1mRpo1w",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/unsplash/related-photos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `photo` | string | yes | Photo id, slug or https://unsplash.com/photos/{slug} URL.  |

## Details

The Unsplash Related Photos API retrieves the first 20 related images displayed for a specific Unsplash photo. It requires a single photo identifier passed as an ID, a slug, or a full Unsplash photo URL. The response includes photo metadata, image file URLs across multiple resolutions, and photographer details.

### Use cases

- Displaying visually similar image suggestions on a photo details page.
- Offering alternative background image choices in design and editing software.
- Automating visual asset discovery for related content themes.
- Generating related image galleries based on a user's selected photo.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/unsplash/related-photos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"photo": "Ekfr1mRpo1w"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `photo` | string | Yes | Photo id, slug or https://unsplash.com/photos/{slug} URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "observed_at_ms": 1798333055792,
  "photo_id": "Ekfr1mRpo1w",
  "results": [
    {
      "alt_description": "Rippling sand dunes under warm sunlight",
      "asset_type": "photo",
      "color": "#594026",
      "created_at": "2026-03-30T11:48:02Z",
      "description": null,
      "download_page": "https://unsplash.com/photos/-hYHLO5bj_4/download",
      "height": 4000,
      "id": "-hYHLO5bj_4",
      "license": {
        "name": "Unsplash License",
        "url": "https://unsplash.com/license"
      },
      "likes": 0,
      "plus": false,
      "premium": false,
      "promoted_at": null,
      "sponsorship": null,
      "url": "https://unsplash.com/photos/rippling-sand-dunes-under-warm-sunlight--hYHLO5bj_4",
      "urls": {
        "full": "https://images.unsplash.com/photo-1774871207604-e0cf585369bc?ixlib=rb-4.1.0&q=85&fm=jpg&crop=entropy&cs=srgb",
        "raw": "https://images.unsplash.com/photo-1774871207604-e0cf585369bc?ixlib=rb-4.1.0",
        "regular": "https://images.unsplash.com/photo-1774871207604-e0cf585369bc?ixlib=rb-4.1.0&q=80&fm=jpg&crop=entropy&cs=tinysrgb&w=1080&fit=max",
        "small": "https://images.unsplash.com/photo-1774871207604-e0cf585369bc?ixlib=rb-4.1.0&q=80&fm=jpg&crop=entropy&cs=tinysrgb&w=400&fit=max"
      },
      "user": {
        "for_hire": true,
        "id": "OMTXEXwWr74",
        "name": "MOHAMED ABUKAR",
        "portfolio_url": "https://www.instagram.com/mohamed__abukar_koor",
        "total_photos": 41,
        "url": "https://unsplash.com/@koorwayne",
        "username": "koorwayne"
      },
      "width": 6000
    }
  ],
  "total": 600
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of related photo objects returned in the current response array. |
| `photo_id` | The unique identifier of the source photo used to find related images. |
| `total` | The total number of related photos associated with the requested image. |
| `results[].id` | The unique string identifier for the related photo. |
| `results[].urls.regular` | A direct URL to the photo scaled to a maximum width of 1080 pixels. |
| `results[].width` | The original pixel width of the related photo. |
| `results[].height` | The original pixel height of the related photo. |
| `results[].likes` | The total number of likes the photo has received on Unsplash. |
| `results[].user.username` | The Unsplash username of the photographer who uploaded the image. |
| `results[].license.name` | The name of the usage license applied to the photo. |

### Notes

- The input parameter `photo` accepts an Unsplash photo ID, a photo slug, or a full web URL formatted like `https://unsplash.com/photos/{slug}`.
- Responses return a fixed batch of up to 20 related photos in the `results` array without pagination parameters.
- To look up the complete profile and metadata for a specific image in the results, query [unsplash/get-photo](/apis/unsplash/get-photo).
- Data comes from Unsplash and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/unsplash/related-photos.json`](../../../catalog/models/unsplash/related-photos.json) · Store page: https://www.sandbase.ai/model/unsplash/related-photos
