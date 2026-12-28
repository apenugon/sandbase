# Flickr Photo Details and License API: pricing, parameters and code examples

`flickr/photo-detail` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fphoto-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Get metadata, dimensions, direct image links, and license information for a single Flickr photo using its web URL or short link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fphoto-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fphoto-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/photo-detail", "url": "https://www.flickr.com/photos/kaymann/55722586735/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/photo-detail', {'url': 'https://www.flickr.com/photos/kaymann/55722586735/'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/photo-detail", {
  "url": "https://www.flickr.com/photos/kaymann/55722586735/"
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
	result, err := c.Run(ctx, "flickr/photo-detail", sandbase.Params{
		"url": "https://www.flickr.com/photos/kaymann/55722586735/",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/photo-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | A Flickr photo link such as https://www.flickr.com/photos/kaymann/55722586735/, or a flic.kr/p/ short link.  |

## Details

This endpoint retrieves metadata for an individual photo on Flickr. It provides image dimensions, direct file links, creator profile links, and legal licensing terms. The query requires a standard Flickr photo URL or a flic.kr short link.

### Use cases

- Verify image usage rights and licensing terms prior to displaying media in external projects.
- Extract direct full-resolution image links and square thumbnail links for web embedding.
- Inspect photo pixel dimensions to format responsive layout containers.
- Attribute photographers accurately by retrieving their display names and profile links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/photo-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.flickr.com/photos/kaymann/55722586735/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | A Flickr photo link such as https://www.flickr.com/photos/kaymann/55722586735/, or a flic.kr/p/ short link. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "photo_detail",
  "platform": "flickr",
  "results": {
    "author_name": "kaymann+l+woo",
    "author_url": "https://www.flickr.com/photos/kaymann/",
    "height": 683,
    "id": "55722586735",
    "image_url": "https://live.staticflickr.com/65535/55722586735_51ed1b1a8e_b.jpg",
    "license": "All Rights Reserved",
    "media_type": "image",
    "platform": "flickr",
    "short_url": "http://flic.kr/p/2sU1PG4",
    "thumbnail_url": "https://live.staticflickr.com/65535/55722586735_51ed1b1a8e_q.jpg",
    "title": "What are the cats plotting?  Ring Leader Maggie expression doesn’t look good",
    "url": "https://www.flickr.com/photos/kaymann/55722586735/",
    "width": 1024
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | The unique numeric identifier of the photo. |
| `results.title` | The title of the photo provided by the photographer. |
| `results.author_name` | The display name of the photo owner. |
| `results.author_url` | The web profile link of the photographer on Flickr. |
| `results.license` | The copyright or licensing terms applied to the image. |
| `results.image_url` | The direct web address for the full-resolution image file. |
| `results.thumbnail_url` | The direct web address for the square thumbnail image. |
| `results.width` | The width of the retrieved image in pixels. |
| `results.height` | The height of the retrieved image in pixels. |
| `results.short_url` | The shortened flic.kr link pointing to the photo page. |

### Notes

- Accepts standard Flickr photo page URLs as well as flic.kr short links in the url parameter.
- Dimensions reflect the width and height of the image accessible at image_url.
- License values report exact legal rights, such as All Rights Reserved or specific Creative Commons terms.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/photo-detail.json`](../../../catalog/models/flickr/photo-detail.json) · Store page: https://www.sandbase.ai/model/flickr/photo-detail
