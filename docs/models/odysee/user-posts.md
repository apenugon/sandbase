# Odysee Channel Posts API: pricing, parameters and code examples

`odysee/user-posts` · data API · Odysee · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/odysee.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=odysee%2Fuser-posts#inspect)

**Price:** $0.048–$0.48 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List content posts from a specified Odysee channel identifier. Returns item details such as video titles, view metrics, duration, tags, and URLs.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.048 |
| limit=20 | 0.048 |
| limit=200 | 0.48 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.048 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=odysee%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "odysee/user-posts", "username": "@lbry"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('odysee/user-posts', {'username': '@lbry'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("odysee/user-posts", {
  "username": "@lbry"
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
	result, err := c.Run(ctx, "odysee/user-posts", sandbase.Params{
		"username": "@lbry",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/odysee/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts content for the user_posts and tag actions. Allowed values are newest (sorts by post date) and popular (sorts by support amount metrics). Note that popular does not measure total view count or like count.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. default `20`; range 1–200 |
| `username` | string | yes | Specifies the channel identifier for the user_posts action. Accepts a channel name, @name, or a full Odysee channel URL. Anything after a colon (the claim ID) is dropped, so check the result when channel names overlap.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

Retrieves video and media posts belonging to an Odysee creator channel. It requires a channel handle, name, or URL, with optional sorting and pagination controls. Responses provide structured post data including view counts, release timestamps, and content descriptors.

### Use cases

- Track view counts and metrics across a channel's uploaded media catalog.
- Archive video titles, descriptions, and direct URLs for specific creators.
- Monitor new video releases from target channels on a routine schedule.
- Extract tags and assigned languages to assess topical trends across channels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/odysee/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "@lbry"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the channel identifier for the user_posts action. Accepts a channel name, @name, or a full Odysee channel URL. Anything after a colon (the claim ID) is dropped, so check the result when channel names overlap. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts content for the user_posts and tag actions. Allowed values are newest (sorts by post date) and popular (sorts by support amount metrics). Note that popular does not measure total view count or like count. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 20,
  "next_page_token": "pt1.mYrjdIgdnfTCHIngHn0xAS0vYiJnCzCLemusMd_o-i6FUSvU54DxLh77pq6ulCQd0thm6PEYC39DIyWV-3C0bSmea_NQpN1odEpqi_9yCPHbkzTXjdxcrfp1cNVuqX787eV-JD9Xa3ozCgQSU3M6lJolZ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "odysee",
  "results": [
    {
      "channel_id": "3fda836a92faaceedfe398225fb9b2ee2ed1f01a",
      "channel_name": "@lbry",
      "channel_url": "https://odysee.com/@lbry:3f",
      "description": "Big thanks to @MH for this ❤️",
      "duration_sec": 143,
      "duration_seconds": 143,
      "id": "7a416c44a6888d94fe045241bbac055c726332aa",
      "languages": [
        "en"
      ],
      "media_type": "video",
      "platform": "odysee",
      "published_at": "2020-12-01T18:48:00+00:00",
      "tags": [
        "media"
      ],
      "thumbnail_url": "https://spee.ch/6/c10a143c7372d48c.jpg",
      "title": "Introducing Odysee: A Short Video",
      "url": "https://odysee.com/@lbry:3f/odysee:7a",
      "view_count": 162260
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Opaque token string to provide in the subsequent request for the next page of records. |
| `results[].id` | Unique claim identifier for the post. |
| `results[].title` | Title of the post or video. |
| `results[].description` | Text summary provided by the channel owner. |
| `results[].duration_seconds` | Playtime of the media item in seconds. |
| `results[].published_at` | Timestamp indicating when the post became available on the platform. |
| `results[].tags[]` | Topic keywords assigned to the item. |
| `results[].url` | Direct web address for the content on Odysee. |
| `results[].view_count` | Total recorded views for the item. |

### Notes

- The username parameter accepts a channel name, an @handle, or a full channel URL; any claim ID following a colon is omitted automatically.
- Pagination uses page_token, which remains valid for 24 hours and is absent on the final page.
- The sort parameter supports newest for date order or popular for ordering based on support amounts rather than view counts.
- The limit parameter accepts integer values from 1 to 200, defaulting to 20.

### Pricing

$0.048 per block of 20 rows: the default 20 rows cost $0.048, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/odysee/user-posts.json`](../../../catalog/models/odysee/user-posts.json) · Store page: https://www.sandbase.ai/model/odysee/user-posts
