# Flickr Recent Photos From Multiple Photographers API: pricing, parameters and code examples

`flickr/multi-user-posts` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fmulti-user-posts#inspect)

**Price:** from $0.013416 per run, depending on parameters · **Modes:** sync

List recent photos from up to ten Flickr photographers in a single query. Filter results across the specified user IDs by an optional tag.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.013416 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.013416)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/multi-user-posts", "user_ids": "66325452@N02,37155226@N06"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/multi-user-posts', {'user_ids': '66325452@N02,37155226@N06'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("flickr/multi-user-posts", {
  "user_ids": "66325452@N02,37155226@N06"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "flickr/multi-user-posts", sandbase.Params{
	"user_ids": "66325452@N02,37155226@N06",
})
```

Same call via the path form: `POST /v1/api/flickr/multi-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tag` | string |  | Only photos with this tag, such as sunset.  |
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `user_ids` | string | yes | 1 to 10 photographer NSIDs separated by commas, such as 37155226@N06,66325452@N02. It is charged as one call.  |

## Details

This endpoint returns up to 20 recent photo uploads from one to ten photographer NSIDs. It requires a comma-separated string of user IDs, with optional parameters to filter by a tag or limit the number of returned records. Responses contain image URLs, author details, upload timestamps, and tags.

### Use cases

- Monitor new uploads from a curated list of portfolio accounts.
- Build a multi-artist photography feed displaying recent shots matching a single subject tag.
- Aggregate image previews and direct photo links from select creators for an internal gallery widget.
- Track recent activity across partner photographers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/multi-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_ids": "66325452@N02,37155226@N06"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_ids` | string | Yes | 1 to 10 photographer NSIDs separated by commas, such as 37155226@N06,66325452@N02. It is charged as one call. |
| `tag` | string | No | Only photos with this tag, such as sunset. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "multi_user_posts",
  "count": 20,
  "platform": "flickr",
  "results": [
    {
      "author_id": "37155226@N06",
      "author_name": "Fly Sandman",
      "description": "Independence Day fireworks last year at Seneca. I took a LOT of pictures.",
      "id": "55729611906",
      "image_url": "https://live.staticflickr.com/65535/55729611906_fa52570bf9_b.jpg",
      "platform": "flickr",
      "posted_at": "2026-12-27T02:36:41+00:00",
      "tags": [
        "fireworks"
      ],
      "taken_at": "2025-07-04T21:26:33",
      "thumbnail_url": "https://live.staticflickr.com/65535/55729611906_fa52570bf9_q.jpg",
      "title": "Party Time",
      "url": "https://www.flickr.com/photos/flysandman/55729611906/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of photo items returned in the response. |
| `results[].author_id` | The Flickr user identifier (NSID) of the photographer. |
| `results[].author_name` | The display name of the photographer. |
| `results[].id` | The unique identifier for the photo. |
| `results[].image_url` | The direct URL to the full-size image file. |
| `results[].thumbnail_url` | The direct URL to the square thumbnail image. |
| `results[].posted_at` | The timestamp indicating when the photo was uploaded, in ISO 8601 format. |
| `results[].taken_at` | The timestamp indicating when the photo was captured. |
| `results[].tags[]` | A keyword tag assigned to the photo. |
| `results[].url` | The web page URL of the photo on Flickr. |

### Notes

- Provide between 1 and 10 comma-separated photographer NSIDs in the user_ids parameter.
- Results are mostly ordered newest first, but sort by posted_at if strict chronological sorting is required.
- The limit parameter caps the returned items up to a maximum of 20 results.
- The tag parameter filters results across all specified users to only photos with that exact tag.

### Pricing

$0.013416 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/multi-user-posts.json`](../../../catalog/models/flickr/multi-user-posts.json) · Store page: https://www.sandbase.ai/model/flickr/multi-user-posts
