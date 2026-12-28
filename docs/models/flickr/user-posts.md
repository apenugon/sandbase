# Flickr User Posts API: pricing, parameters and code examples

`flickr/user-posts` · data API · Flickr · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/flickr.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=flickr%2Fuser-posts#inspect)

**Price:** $0.036–$0.18 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List uploaded photos and videos for a target Flickr account using its internal NSID.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.036 |
| limit=10 | 0.036 |
| limit=50 | 0.18 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.036 * Math.ceil(Math.min(50.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=flickr%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "flickr/user-posts", "user_id": "35067687@N04"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('flickr/user-posts', {'user_id': '35067687@N04'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("flickr/user-posts", {
  "user_id": "35067687@N04"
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
	result, err := c.Run(ctx, "flickr/user-posts", sandbase.Params{
		"user_id": "35067687@N04",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/flickr/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts photos and videos in search (defaults to relevance) and user_posts (defaults to date-posted-desc). Supported values include relevance, interestingness-desc, interestingness-asc, date-posted-desc, date-posted-asc,…  |
| `limit` | integer |  | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. default `10`; range 1–50 |
| `user_id` | string | yes | Specifies the target Flickr user's NSID, such as 12345678@N04, which can be retrieved from the author_id field of search results. It does not accept display names, vanity profile aliases, or full profile URLs.  |
| `username` | string |  | Acts as a compatibility alias for user_id in user_posts. It still requires a valid Flickr NSID rather than a human-readable display name, and public user_posts requests must still include the required user_id parameter.  |
| `author_id` | string |  | Specifies the target Flickr NSID in the format 12345678@N04. This is an internal NSID—not a username—and should be extracted from the author_id field returned in search responses.  |
| `media_type` | string |  | Filters media scope with allowed values: photos (photos only), videos (videos only), or all (all media). Defaults to photos in search and all in user_posts. This parameter controls query filtering and does not…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns media items uploaded by a specific Flickr user, providing image URLs, titles, upload dates, and capture dates. It requires the account's internal NSID rather than a screen name or profile URL. Callers can filter by media format, choose sort ordering, and traverse multiple pages using a cursor token.

### Use cases

- Retrieve photo and video archives from a specific photographer's Flickr profile.
- Monitor new image uploads from institutional accounts like space agencies or museums.
- Extract direct image links and capture timestamps for digital media collections.
- Isolate and collect video assets uploaded by a target creator.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/flickr/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "35067687@N04"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Specifies the target Flickr user's NSID, such as 12345678@N04, which can be retrieved from the author_id field of search results. It does not accept display names, vanity profile aliases, or full profile URLs. |
| `author_id` | string | No | Specifies the target Flickr NSID in the format 12345678@N04. This is an internal NSID—not a username—and should be extracted from the author_id field returned in search responses. |
| `media_type` | string | No | Filters media scope with allowed values: photos (photos only), videos (videos only), or all (all media). Defaults to photos in search and all in user_posts. This parameter controls query filtering and does not determine whether raw source files are downloaded. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts photos and videos in search (defaults to relevance) and user_posts (defaults to date-posted-desc). Supported values include relevance, interestingness-desc, interestingness-asc, date-posted-desc, date-posted-asc, date-taken-desc, and date-taken-asc. Upload dates (date-posted) and capture dates (date-taken) represent distinct attributes and cannot be used interchangeably. |
| `username` | string | No | Acts as a compatibility alias for user_id in user_posts. It still requires a valid Flickr NSID rather than a human-readable display name, and public user_posts requests must still include the required user_id parameter. |
| `limit` | integer | No | Rows to return, 1 to 50 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 10,
  "next_page_token": "pt1.6UwVRri099X514dWg5D61AJBv62oSvogeyuxxIocq6PVcQLn2LEU6reaWZ3G8pk8__z4k-kSa6bE-kJW9kxzmmcRlp20m-xXZgaGgWwloaEmx34tBtAU8EdX0nXwy-eH3oDd9MvMtywx4SsSTGOfFv3SA...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "flickr",
  "results": [
    {
      "author_id": "35067687@N04",
      "author_name": "NASA HQ PHOTO",
      "id": "55706818220",
      "image_url": "https://live.staticflickr.com/65535/55706818220_d982db2e76_b.jpg",
      "media_type": "image",
      "platform": "flickr",
      "posted_at": "2026-12-13T19:02:55+00:00",
      "taken_at": "2026-12-13T10:45:04",
      "title": "Republic of Kazakhstan Artemis Accords Signing (NHQ202612130012)",
      "url": "https://www.flickr.com/photos/nasahqphoto/55706818220/"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of media records returned in the current response page. |
| `next_page_token` | Pagination token used to retrieve the next page of results. |
| `pagination.has_more` | Boolean flag showing whether additional results remain. |
| `results[].id` | Unique numeric identifier for the Flickr media item. |
| `results[].title` | Title or headline assigned to the photo or video. |
| `results[].image_url` | Direct link to the hosted static image file. |
| `results[].media_type` | Format classification of the post, such as image or video. |
| `results[].posted_at` | Timestamp indicating when the media was uploaded to Flickr. |
| `results[].taken_at` | Timestamp indicating when the photo or video was originally captured. |
| `results[].url` | Public web URL for the media post on Flickr. |

### Notes

- The user_id parameter requires a Flickr NSID format (e.g., 12345678@N04); standard display names and vanity profile URLs are not supported.
- To paginate, pass the next_page_token string into page_token on subsequent requests with all other parameters unchanged.
- Results can be restricted using media_type with values photos, videos, or all.
- The limit parameter controls batch size from 1 to 50 items and defaults to 10.

### Pricing

$0.036 per block of 10 rows: the default 10 rows cost $0.036, up to 50 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/flickr/user-posts.json`](../../../catalog/models/flickr/user-posts.json) · Store page: https://www.sandbase.ai/model/flickr/user-posts
