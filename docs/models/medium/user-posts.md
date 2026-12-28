# Medium User Posts API: pricing, parameters and code examples

`medium/user-posts` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fuser-posts#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List articles posted by a specific Medium user along with engagement counts and body text using their username or profile URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=25 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(25.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/user-posts", "username": "medium"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/user-posts', {'username': 'medium'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/user-posts", {
  "username": "medium"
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
	result, err := c.Run(ctx, "medium/user-posts", sandbase.Params{
		"username": "medium",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Provides a compatibility input for full author or publication URLs in user_posts and publication; required username or publication parameters must still be supplied. Returned post lists may include restricted posts…  |
| `limit` | integer |  | Rows to return, 1 to 25 (default 10). Billed per block of 10 rows. default `10`; range 1–25 |
| `username` | string | yes | Specifies a Medium author handle or full author profile URL, formatting standalone handles into https://medium.com/@<handle> to fetch the author's published post list rather than profile metadata.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This API retrieves a list of articles associated with a specified Medium author account. It outputs article titles, reading times, engagement metrics, tags, and post text. A user handle or full author profile link is required as input.

### Use cases

- Tracking claps and comment counts across an author's catalog of articles.
- Archiving text and metadata from specific writers for content research.
- Monitoring output from industry authors to feed internal reader dashboards.
- Evaluating tag distributions and estimated reading times for an author profile.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "medium"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies a Medium author handle or full author profile URL, formatting standalone handles into https://medium.com/@<handle> to fetch the author's published post list rather than profile metadata. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `url` | string | No | Provides a compatibility input for full author or publication URLs in user_posts and publication; required username or publication parameters must still be supplied. Returned post lists may include restricted posts without granting access to paywalled full text. |
| `limit` | integer | No | Rows to return, 1 to 25 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 10,
  "next_page_token": "pt1.tlBV8FQue7vDFdyeOsrTQ27Gu69LpxVCYNRJCAsgBf_mHFoSK8hgUHAShpyXKI0Igah6AiniAsrIgQN8aRV7nfRTv9H1in-jHCW0tAB6xfZkkTeR4GRAymwsG4iA0CLkGFDB8luXyYNDnDdm36F5WmCbc...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "author_name": "Medium",
      "author_url": "https://medium.com/@Medium",
      "author_username": "Medium",
      "comment_count": 66,
      "id": "62edea66ffa4",
      "is_members_only": false,
      "like_count": 5169,
      "platform": "medium",
      "posted_at": "2023-06-28T18:01:22+00:00",
      "publication_name": "The Medium Blog",
      "reading_time_minutes": 1,
      "tags": [
        "medium"
      ],
      "text": "Updating Our Rules — June 2023\nThis month, we are updating our Rules. As the world evolves, so do the ways in which people use Medium. To accommodate this, w...",
      "title": "Updating Our Rules — June 2023",
      "url": "https://medium.com/blog/updating-our-rules-june-2023-62edea66ffa4"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | Unique identifier for the article. |
| `results[].title` | Title of the post. |
| `results[].text` | Article text or preview excerpt. |
| `results[].author_username` | Username handle of the author. |
| `results[].like_count` | Total number of likes or claps on the post. |
| `results[].comment_count` | Number of comments or responses left on the post. |
| `results[].posted_at` | ISO 8601 timestamp of when the post appeared. |
| `results[].reading_time_minutes` | Estimated reading duration in minutes. |
| `results[].tags[]` | Topic keywords assigned to the article. |
| `next_page_token` | Pagination token used to request the next page of results. |

### Notes

- Input the username parameter as a bare handle or as a full profile link.
- Pagination uses next_page_token passed as page_token in subsequent queries, valid for 24 hours.
- The limit parameter controls row count between 1 and 25, defaulting to 10.
- The ten most recent articles include full text or member previews, while older entries contain shorter excerpts.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 25 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/user-posts.json`](../../../catalog/models/medium/user-posts.json) · Store page: https://www.sandbase.ai/model/medium/user-posts
