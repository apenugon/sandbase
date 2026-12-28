# Flickr Group Pool Photos API: pricing, parameters and code examples

`flickr/group-photos` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fgroup-photos#inspect)

**Price:** $0.014395 per run in this example (actual price may vary) · **Modes:** sync

Get the newest photos added to a Flickr group pool using the group's NSID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.014395 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.014395)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fgroup-photos#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fgroup-photos#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/group-photos", "group_id": "34427469792@N01"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/group-photos', {'group_id': '34427469792@N01'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/group-photos", {
  "group_id": "34427469792@N01"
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
	result, err := c.Run(ctx, "flickr/group-photos", sandbase.Params{
		"group_id": "34427469792@N01",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/group-photos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `group_id` | string | yes | The group's NSID, such as 34427469792@N01, not its short name.  |

## Details

This endpoint retrieves the 20 most recent photos submitted to a specific Flickr group pool. It requires the group's NSID identifier, with an optional limit parameter to restrict the number of items returned. The response includes photo URLs, metadata, tags, and author information.

### Use cases

- Monitor fresh photo submissions to community photography groups.
- Aggregate recent visual media for topic-specific photo galleries.
- Track photo tagging patterns across specialized interest groups.
- Analyze posting frequency and member participation in public group pools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/group-photos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"group_id": "34427469792@N01"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `group_id` | string | Yes | The group's NSID, such as 34427469792@N01, not its short name. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "group_photos",
  "count": 20,
  "platform": "flickr",
  "results": [
    {
      "author_id": "34462855@N03",
      "author_name": "andy_AHG",
      "id": "55730083053",
      "image_url": "https://live.staticflickr.com/65535/55730083053_720390cdb5_b.jpg",
      "platform": "flickr",
      "posted_at": "2026-12-27T08:30:30+00:00",
      "tags": [
        "hordronedge"
      ],
      "taken_at": "2009-06-09T15:11:11",
      "thumbnail_url": "https://live.staticflickr.com/65535/55730083053_720390cdb5_q.jpg",
      "title": "Hordron Edge Circle",
      "url": "https://www.flickr.com/photos/andyhemingway/55730083053/in/pool-34427469792@N01"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the photo. |
| `results[].title` | Title assigned to the photo. |
| `results[].author_id` | Flickr NSID of the user who uploaded the photo. |
| `results[].author_name` | Display name or username of the photo author. |
| `results[].image_url` | Direct link to the standard image file. |
| `results[].thumbnail_url` | Direct link to the square thumbnail version of the image. |
| `results[].posted_at` | Timestamp indicating when the photo was uploaded or added. |
| `results[].taken_at` | Timestamp indicating when the camera captured the photo. |
| `results[].tags[]` | Keyword tag attached to the photo. |
| `results[].url` | Web link to view the photo within the group pool context. |

### Notes

- The group_id parameter requires the group's NSID (e.g., 34427469792@N01) rather than its short name or URL alias.
- Responses return a maximum of 20 items in a single call; there are no pagination tokens or subsequent pages.
- Setting the limit parameter only truncates the returned list to at most that number of results.

### Pricing

$0.014395 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/group-photos.json`](../../../catalog/models/flickr/group-photos.json) · Store page: https://www.sandbase.ai/model/flickr/group-photos
