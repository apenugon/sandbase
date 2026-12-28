# MakerWorld Related Models API: pricing, parameters and code examples

`makerworld/related-models` · data API · MakerWorld · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/makerworld.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=makerworld%2Frelated-models#inspect)

**Price:** about $0.01 per call · **Modes:** sync

To widen a shortlist from a known design id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=makerworld%2Frelated-models#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=makerworld%2Frelated-models#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "makerworld/related-models", "design_id": 2151198}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('makerworld/related-models', {'design_id': 2151198})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("makerworld/related-models", {
  "design_id": 2151198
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
	result, err := c.Run(ctx, "makerworld/related-models", sandbase.Params{
		"design_id": 2151198,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/makerworld/related-models` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `design_id` | number | yes | Design id.  |

## Details

This API returns designs that MakerWorld associates with a specified base model, matching the "related models" section on the platform. It takes a numerical design ID along with optional pagination parameters to retrieve design cards with creator details and engagement metrics. Each entry includes metadata such as download counts, print statistics, license details, and preview image links.

### Use cases

- Populate a 'recommended designs' or 'related models' tray on a 3D model detail page.
- Expand automated search results by collecting alternative designs linked to a seed model.
- Analyze common tags and categories among clusters of related designs.
- Build automated discovery feeds based on a user's recently printed or liked design.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/makerworld/related-models" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"design_id": 2151198, "limit": 5}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `design_id` | number | Yes | Design id. |
| `limit` | number | No | Limit. |
| `offset` | number | No | Offset. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "design_id": 2151198,
  "limit": 5,
  "next_offset": 5,
  "observed_at_ms": 1798333159209,
  "offset": 0,
  "results": [
    {
      "boost_count": 1003,
      "collection_count": 28602,
      "comment_count": 208,
      "contest": null,
      "cover": "https://makerworld.bblmw.com/makerworld/model/US3dd0fd0a8276be/design/2025-03-06_8321df922c3ee.jpg",
      "created_at": "2025-03-06T14:24:47Z",
      "creator": {
        "avatar": "https://public-cdn.bblmw.com/avatar/3459815783/2025-02-18_52ba1c1e0d52f8.jpg",
        "certificated": false,
        "handle": "LeBuhmi",
        "name": "Jan",
        "uid": 3459815783,
        "url": "https://makerworld.com/en/@LeBuhmi"
      },
      "design_type": 0,
      "download_count": 33132,
      "id": 1181077,
      "is_exclusive": true,
      "is_printable": true,
      "is_staff_picked": false,
      "license": "Standard Digital File License",
      "like_count": 9006,
      "nsfw": false,
      "print_count": 23575,
      "slug": "stylish-pistachio-bowl",
      "tags": [
        "bowl"
      ],
      "title": "Stylish Pistachio Bowl",
      "url": "https://makerworld.com/en/models/1181077-stylish-pistachio-bowl"
    }
  ],
  "total": 391
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of related model items returned in the current response batch. |
| `next_offset` | The offset value to pass in subsequent requests to retrieve the next page of results. |
| `total` | The total number of related models available for the specified design ID. |
| `results[].id` | The unique numerical identifier for the related design model. |
| `results[].title` | The display name or title of the related 3D design. |
| `results[].cover` | The URL linking to the primary preview image of the design. |
| `results[].created_at` | The publication timestamp of the design formatted as an ISO 8601 string. |
| `results[].download_count` | The cumulative number of times the model files have been downloaded. |
| `results[].creator.uid` | The numerical user identifier of the model's designer. |
| `results[].tags` | An array of text keywords and categories associated with the design. |

### Notes

- To paginate through results, provide the integer returned in `next_offset` as the `offset` parameter in the subsequent request.
- The `limit` parameter controls how many model cards are returned per page, defaulting to 5 in the example.
- Use [makerworld/get-model](/apis/makerworld/get-model) to retrieve the full specifications and profile for any design ID discovered in `results[].id`.
- Data comes from MakerWorld and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/makerworld/related-models.json`](../../../catalog/models/makerworld/related-models.json) · Store page: https://www.sandbase.ai/model/makerworld/related-models
