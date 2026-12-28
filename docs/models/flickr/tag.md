# Flickr Photos by Tag API: pricing, parameters and code examples

`flickr/tag` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Ftag#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

Retrieve the latest public photos matching one or more tags on Flickr. Accepts up to ten comma-separated tags and an optional match mode.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Ftag#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Ftag#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/tag", "tag": "sunset"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/tag', {'tag': 'sunset'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/tag", {
  "tag": "sunset"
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
	result, err := c.Run(ctx, "flickr/tag", sandbase.Params{
		"tag": "sunset",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/tag` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string | yes | One tag, such as sunset, or up to 10 separated by commas.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `match` | string |  | With several tags: all (default) or any.  |

## Details

This endpoint returns the newest public photos tagged with specified terms on Flickr. Users can provide a single tag or up to ten comma-separated tags, matching either all or any of them. The output includes direct image links, titles, timestamps, and author identifiers.

### Use cases

- Monitor recent public photos tagged with specific locations or events.
- Aggregate public imagery matching specific camera brands or gear tags.
- Collect image and thumbnail links for topic-based visual galleries.
- Discover active Flickr photographers based on specialized subject tags.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/tag" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"tag": "sunset"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tag` | string | Yes | One tag, such as sunset, or up to 10 separated by commas. |
| `match` | string | No | With several tags: all (default) or any. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "tag",
  "count": 20,
  "platform": "flickr",
  "results": [
    {
      "author_id": "51035555243@N01",
      "author_name": "Thomas Hawk",
      "id": "55730125329",
      "image_url": "https://live.staticflickr.com/65535/55730125329_f8d4761ba9_b.jpg",
      "platform": "flickr",
      "posted_at": "2026-12-27T08:01:28+00:00",
      "tags": [
        "america"
      ],
      "taken_at": "2014-11-14T18:11:13",
      "thumbnail_url": "https://live.staticflickr.com/65535/55730125329_f8d4761ba9_q.jpg",
      "title": "West Texas Sunsets",
      "url": "https://www.flickr.com/photos/thomashawk/55730125329/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of photo entries returned in the response. |
| `results[].id` | Unique identifier for the photo. |
| `results[].author_name` | Screen name of the photographer or account owner. |
| `results[].title` | Title of the photo. |
| `results[].image_url` | Direct URL to the large resolution version of the image. |
| `results[].thumbnail_url` | Direct URL to the square thumbnail version of the image. |
| `results[].url` | Web page URL for the photo on Flickr. |
| `results[].posted_at` | Date and time when the photo was added to Flickr, formatted in ISO 8601. |
| `results[].tags[]` | Keyword tag attached to the photo. |

### Notes

- Supply up to 10 comma-separated tags in the tag field.
- The match parameter defaults to 'all' and can be set to 'any' to widen results.
- Returns up to 20 results in a single call without next-page pagination.
- Setting limit only reduces the number of returned items and does not fetch extra items.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/tag.json`](../../../catalog/models/flickr/tag.json) · Store page: https://www.sandbase.ai/model/flickr/tag
