# Flickr User Favorite Photos API: pricing, parameters and code examples

`flickr/user-favorites` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fuser-favorites#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

List up to 20 of the most recently favorited photos for a specified Flickr user account.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fuser-favorites#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fuser-favorites#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/user-favorites", "user_id": "162492533@N02"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/user-favorites', {'user_id': '162492533@N02'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/user-favorites", {
  "user_id": "162492533@N02"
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
	result, err := c.Run(ctx, "flickr/user-favorites", sandbase.Params{
		"user_id": "162492533@N02",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/user-favorites` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `user_id` | string | yes | The user's NSID, such as 37155226@N06, the author_id on result rows, not a display name.  |

## Details

This endpoint returns metadata for photos that a given Flickr account marked as favorites, ordered from most recent to oldest. It requires the user's Flickr NSID and accepts an optional limit parameter to restrict the count. Results include direct image links, author information, descriptions, tags, and timestamps.

### Use cases

- Track the photography styles and subjects that catch a user's attention.
- Display an updated stream of favorited photos on an external portfolio or dashboard.
- Discover active photographers through another user's curated favorites list.
- Collect image metadata and associated tags for photography research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/user-favorites" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "162492533@N02"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | The user's NSID, such as 37155226@N06, the author_id on result rows, not a display name. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_favorites",
  "count": 20,
  "platform": "flickr",
  "results": [
    {
      "author_id": "79666906@N05",
      "author_name": "Jay Packer",
      "description": "The American Goldfinch is a small, colorful finch found throughout much of North America, breeding from southern Canada across the northern and central Unite...",
      "id": "55727269790",
      "image_url": "https://live.staticflickr.com/65535/55727269790_d2a9ed3d6d_b.jpg",
      "platform": "flickr",
      "posted_at": "2026-12-25T05:32:01+00:00",
      "tags": [
        "northamerica"
      ],
      "taken_at": "2022-01-04T10:01:33",
      "thumbnail_url": "https://live.staticflickr.com/65535/55727269790_d2a9ed3d6d_q.jpg",
      "title": "American Goldfinch, nonbreeding male",
      "url": "https://www.flickr.com/photos/jaypacker/55727269790/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of photo items returned in the response. |
| `results[].id` | Unique identifier for the photo. |
| `results[].author_id` | Flickr NSID of the user who uploaded the photo. |
| `results[].author_name` | Display name of the photo's uploader. |
| `results[].title` | Title of the photo. |
| `results[].image_url` | Direct link to the photo image file. |
| `results[].thumbnail_url` | Direct link to the square thumbnail version of the photo. |
| `results[].posted_at` | Timestamp indicating when the photo was uploaded to the platform. |
| `results[].tags[]` | Individual keyword tag applied to the photo. |
| `results[].url` | Web address for the photo page on Flickr. |

### Notes

- The user_id parameter requires the account's Flickr NSID (such as 162492533@N02) rather than a public username.
- This endpoint returns at most 20 favorites in a single response and does not support pagination for older items.
- The limit parameter only truncates the results to fewer items and cannot fetch beyond the initial 20.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/user-favorites.json`](../../../catalog/models/flickr/user-favorites.json) · Store page: https://www.sandbase.ai/model/flickr/user-favorites
