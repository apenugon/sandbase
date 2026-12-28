# Flickr Photos From Followed Users API: pricing, parameters and code examples

`flickr/contact-photos` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fcontact-photos#inspect)

**Price:** $0.013416 per run in this example (actual price may vary) · **Modes:** sync

Get recent photos uploaded by accounts that a target Flickr user follows using their NSID. Results return image URLs, titles, author details, and upload timestamps.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.013416 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013416)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fcontact-photos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fcontact-photos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/contact-photos", "user_id": "66325452@N02"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/contact-photos', {'user_id': '66325452@N02'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/contact-photos", {
  "user_id": "66325452@N02"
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
	result, err := c.Run(ctx, "flickr/contact-photos", sandbase.Params{
		"user_id": "66325452@N02",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/contact-photos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `user_id` | string | yes | Whose follows to read: the user's NSID, such as 37155226@N06, the author_id on result rows, not a display name.  |
| `include_all` | string |  | false (default) gives the newest photo from each person; true gives all their recent ones.  |

## Details

This endpoint returns up to 20 of the newest photos uploaded by contacts that a given user follows. It requires a Flickr user NSID and can return either one photo per followed contact or multiple recent photos per person. Each entry includes direct image URLs, titles, descriptions, and capture dates.

### Use cases

- Display a visual activity feed of recent photography from an account's followed network.
- Monitor new uploads across multiple contacts in a single query.
- Collect recent image links and metadata from photographers followed by a target profile.
- Analyze upload schedules and camera capture timestamps within a user's network.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/contact-photos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "66325452@N02"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Whose follows to read: the user's NSID, such as 37155226@N06, the author_id on result rows, not a display name. |
| `include_all` | string | No | false (default) gives the newest photo from each person; true gives all their recent ones. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "contact_photos",
  "count": 11,
  "platform": "flickr",
  "results": [
    {
      "author_id": "29750062@N06",
      "author_name": "wanderflechten",
      "id": "55729332500",
      "image_url": "https://live.staticflickr.com/65535/55729332500_58db1995f2_b.jpg",
      "platform": "flickr",
      "posted_at": "2026-12-26T16:44:29+00:00",
      "taken_at": "2026-12-25T10:10:10",
      "thumbnail_url": "https://live.staticflickr.com/65535/55729332500_58db1995f2_q.jpg",
      "title": "(Untitled)",
      "url": "https://www.flickr.com/photos/wanderflechten/55729332500/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of photo items returned in the response. |
| `results[].id` | Unique numeric identifier for the photo. |
| `results[].author_id` | Flickr NSID of the account that posted the photo. |
| `results[].author_name` | Display name or username of the photographer. |
| `results[].title` | Title assigned to the image. |
| `results[].description` | Text description provided for the photo. |
| `results[].image_url` | Direct URL to the large version of the image file. |
| `results[].thumbnail_url` | Direct URL to a square thumbnail version of the image. |
| `results[].posted_at` | Date and time when the photo was uploaded, formatted in ISO 8601. |
| `results[].taken_at` | Date and time when the image was captured based on camera metadata. |

### Notes

- The user_id parameter requires a Flickr NSID format (for example, 66325452@N02) rather than a vanity handle or display name.
- The call yields at most 20 photos in a single response, and pagination is not supported.
- By default, the response contains only the single newest image per followed user unless include_all is set to true.
- Setting limit reduces the returned list length to that number, but does not query older photos beyond the top 20 available.

### Pricing

$0.013416 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/contact-photos.json`](../../../catalog/models/flickr/contact-photos.json) · Store page: https://www.sandbase.ai/model/flickr/contact-photos
