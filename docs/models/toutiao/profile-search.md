# Toutiao Profile Post Search API: pricing, parameters and code examples

`toutiao/profile-search` · data API · Toutiao · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/toutiao.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=toutiao%2Fprofile-search#inspect)

**Price:** $0.001–$0.005 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search and list posts from a specific Toutiao user profile using keywords and a profile identifier.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.001 |
| limit=20 | 0.001 |
| limit=100 | 0.005 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fprofile-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=toutiao%2Fprofile-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "toutiao/profile-search", "user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw", "keyword": "科技"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('toutiao/profile-search', {'user_id': 'MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw', 'keyword': '科技'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("toutiao/profile-search", {
  "user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw",
  "keyword": "科技"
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
	result, err := c.Run(ctx, "toutiao/profile-search", sandbase.Params{
		"user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw",
		"keyword": "科技",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/toutiao/profile-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `keyword` | string | yes | Search query string for searching posts specifically within the target profile specified by user_id in profile_search. It does not perform platform-wide Toutiao searches.  |
| `user_id` | string | yes | Target user profile token or secUid, typically starting with MS4w. A full Toutiao profile URL can also be passed in this field. It does not accept display nicknames or short numeric UIDs.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns matching posts from an individual Toutiao user account based on a search term. It requires a target profile identifier or URL alongside a search keyword. Results include post details and engagement metrics such as reads, impressions, and likes.

### Use cases

- Track specific topics covered by a creator over time.
- Locate relevant articles within an individual author's feed.
- Analyze impression and read counts for targeted subject matters across a single profile.
- Monitor brand or competitor mentions within a selected creator's past posts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/toutiao/profile-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_id": "MS4wLjABAAAA3KU9ifwN12G41E6PJRpZgIfzVrXWQ4WPF66ns54c0uw", "keyword": "科技"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_id` | string | Yes | Target user profile token or secUid, typically starting with MS4w. A full Toutiao profile URL can also be passed in this field. It does not accept display nicknames or short numeric UIDs. |
| `keyword` | string | Yes | Search query string for searching posts specifically within the target profile specified by user_id in profile_search. It does not perform platform-wide Toutiao searches. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile_search",
  "count": 20,
  "next_page_token": "pt1.hd3w6mpd32rOTA5QxvuZkermtMLuV2DvTuLcptQb_BtCxXigKcRtZSjm3vrMNADcxM-Pfc7ip-AJiqgEPVpWhg97TjmQb6hJajpgmtotO2dvfL7YdXPWzW_n9fXCJAN36ZqYW4FX55aIKqy44GTNNiZFw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "toutiao",
  "results": [
    {
      "comment_count": 0,
      "id": "1876663514792960",
      "impression_count": 1274,
      "like_count": 0,
      "platform": "toutiao",
      "posted_at": "2026-09-18 18:03",
      "read_count": 44,
      "share_count": 0,
      "type": "article",
      "url": "https://www.toutiao.com/article/1876663514792960"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of items returned in the current response. |
| `next_page_token` | Token used to retrieve the subsequent page of search results. |
| `pagination.has_more` | Indicates whether additional result pages are available. |
| `results[].id` | Unique identifier of the post. |
| `results[].type` | Content format classification of the item, such as article. |
| `results[].posted_at` | Timestamp indicating when the post was shared. |
| `results[].read_count` | Total view or read count accumulated by the item. |
| `results[].impression_count` | Number of times the item was displayed in user feeds. |
| `results[].like_count` | Total number of likes recorded on the item. |
| `results[].url` | Direct web address of the post on Toutiao. |

### Notes

- The user_id parameter requires a profile secUid token (typically starting with MS4w) or a full profile URL; display names and numeric IDs are not accepted.
- Searches execute strictly within the specified user's profile rather than across the wider Toutiao platform.
- To request subsequent pages, supply the next_page_token from the prior response without altering the other parameters.

### Pricing

$0.001 per block of 20 rows: the default 20 rows cost $0.001, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/toutiao/profile-search.json`](../../../catalog/models/toutiao/profile-search.json) · Store page: https://www.sandbase.ai/model/toutiao/profile-search
