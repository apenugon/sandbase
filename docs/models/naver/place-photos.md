# Naver Place Photos API: pricing, parameters and code examples

`naver/place-photos` · data API · Naver · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/naver.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=naver%2Fplace-photos#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Images of one place.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-photos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=naver%2Fplace-photos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "naver/place-photos", "place_id": "1501340733"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('naver/place-photos', {'place_id': '1501340733'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("naver/place-photos", {
  "place_id": "1501340733"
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
	result, err := c.Run(ctx, "naver/place-photos", sandbase.Params{
		"place_id": "1501340733",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/naver/place-photos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `place_id` | string | yes | Naver Place business id. Pattern: ^[0-9]{1,20}$.  |
| `sections` | array |  | Photo viewer sections to read; the page asks for all six.  |
| `continuation` | string |  | next from the previous page (a JSON object of section id to last cursor).  |
| `business_type` | string |  | Place vertical (place works for every business). Pattern: ^[a-z]{1,30}$.  |

## Details

This API retrieves photos and videos published for a Naver Place across multiple sections, including official business photos, visitor review uploads, and clips. It requires a Naver Place business ID and optionally accepts specific section filters or a continuation token to retrieve subsequent pages.

### Use cases

- Displaying official store photos and visitor media in a local business directory.
- Auditing user-submitted and business-uploaded imagery for brand compliance.
- Extracting image URLs and dimensions to generate responsive photo galleries for venues.
- Monitoring new visual content and video clips associated with a specific venue over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/naver/place-photos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"place_id": "1501340733"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `business_type` | string | No | Place vertical (place works for every business). Pattern: ^[a-z]{1,30}$. |
| `continuation` | string | No | next from the previous page (a JSON object of section id to last cursor). |
| `place_id` | string | Yes | Naver Place business id. Pattern: ^[0-9]{1,20}$. |
| `sections` | array<string> | No | Photo viewer sections to read; the page asks for all six. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "business_type": "place",
  "count": 85,
  "cursors": [
    {
      "has_next": true,
      "id": "biz",
      "last_cursor": "20",
      "start_index": 20
    }
  ],
  "next": "{\"biz\":\"20\",\"placeReview\":\"^^^U1NtaVJ2RldIRnk4M3FVM0szMUlrelg4Rk0vaWw2MHhFd0lWV3dwNDVnSy9YRVd3bXgxRlFSbThaSHVYWVRDZGQwQW43VUh5dTZoZFdwcmJWNjNadHIwOTIyMlVVVi8...",
  "observed_at_ms": 1798333144900,
  "photos": [
    {
      "author": null,
      "business_name": "생활생돈 선릉본점",
      "clip": null,
      "date": null,
      "description": null,
      "external_link": null,
      "height": 1000,
      "link_url": "",
      "media_format": "image",
      "media_source": "business",
      "origin_type": null,
      "original_url": "https://ldb-phinf.pstatic.net/20261127_1/1795745713175pupck_JPEG/KakaoTalk_20261127_095902851_13.jpg",
      "source_title": null,
      "thumbnail_url": "https://search.pstatic.net/common/?autoRotate=true&quality=95&type=w750&src=https%3A%2F%2Fldb-phinf.pstatic.net%2F20261127_1%2F1795745713175pupck_JPEG%2FKaka...",
      "title": "생활생돈 선릉본점",
      "video": null,
      "view_id": "cocoa",
      "visitor_review": null,
      "width": 1500
    }
  ],
  "place_id": "1501340733",
  "place_name": "생활생돈 선릉본점",
  "sections": [
    "biz"
  ],
  "source_url": "https://pcmap.place.naver.com/place/1501340733/photo"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `place_id` | The unique numeric Naver Place identifier for the business. |
| `count` | Total number of photo and video items returned in the current response. |
| `next` | Serialized JSON string mapping section identifiers to pagination cursors for fetching the next page. |
| `cursors[].id` | The identifier of the photo section, such as biz, placeReview, or clip. |
| `cursors[].has_next` | Boolean indicating whether additional media items are available in this specific section. |
| `photos[].original_url` | Direct URL to the full-resolution source image file. |
| `photos[].thumbnail_url` | URL for the resized and optimized preview thumbnail. |
| `photos[].media_source` | Origin category of the media, such as business for owner-uploaded files. |
| `photos[].width` | Width of the original media item in pixels. |
| `photos[].height` | Height of the original media item in pixels. |

### Notes

- To request subsequent pages, pass the value of the 'next' field into the 'continuation' parameter while keeping 'place_id', 'business_type', and 'sections' identical.
- The 'sections' parameter can be customized to query specific subsets, such as business photos ('biz') or review media ('placeReview').
- To retrieve written text and ratings alongside user review photos, pair this endpoint with [naver/place-visitor-reviews](/apis/naver/place-visitor-reviews).
- Data comes from Naver Place and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/naver/place-photos.json`](../../../catalog/models/naver/place-photos.json) · Store page: https://www.sandbase.ai/model/naver/place-photos
