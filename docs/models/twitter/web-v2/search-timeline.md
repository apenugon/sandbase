# Twitter Search Results API: pricing, parameters and code examples

`twitter/web-v2/search-timeline` · data API · Twitter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/twitter.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fweb-v2%2Fsearch-timeline#inspect)

**Price:** $0.02 per call · **Modes:** sync

Search posts, users, or lists on Twitter by keyword and category type.

## Pricing

- **$0.02 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb-v2%2Fsearch-timeline#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fweb-v2%2Fsearch-timeline#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/web-v2/search-timeline", "keyword": "Elon Musk"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/web-v2/search-timeline', {'keyword': 'Elon Musk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/web-v2/search-timeline", {
  "keyword": "Elon Musk"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "twitter/web-v2/search-timeline", sandbase.Params{
		"keyword": "Elon Musk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/web-v2/search-timeline` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Cursor  |
| `keyword` | string | yes | Search keyword  |
| `need_format` | boolean |  | twitter / Whether to format the response into the simplified / twitter / web structure (default False returns raw X GraphQL)  |
| `search_type` | string |  | Search type  |

## Details

This endpoint returns matching posts, user profiles, or lists for a given query. It requires a keyword string and accepts filters such as search category and pagination cursors. Responses can be retrieved as raw timeline data or as a simplified formatted structure.

### Use cases

- Track public brand or product mentions across recent posts.
- Discover user profiles and influencers operating within a specific niche.
- Monitor real-time discussions surrounding breaking news topics.
- Retrieve high-engagement media posts associated with specific keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/web-v2/search-timeline" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Elon Musk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Search keyword |
| `search_type` | string | No | Search type |
| `cursor` | string | No | Cursor |
| `need_format` | boolean | No | twitter / Whether to format the response into the simplified / twitter / web structure (default False returns raw X GraphQL) |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "search_by_raw_query": {
      "search_timeline": {
        "timeline": {
          "instructions": [
            {
              "entries": [
                "..."
              ],
              "type": "TimelineAddEntries"
            }
          ],
          "responseObjects": {
            "feedbackActions": [
              {
                "key": "-2085265619",
                "value": "..."
              }
            ]
          }
        }
      }
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.search_by_raw_query.search_timeline.timeline.instructions[]` | List of instructions containing search timeline entries and module elements. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].entryId` | Unique identifier string for the timeline entry. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].content.itemContent.tweet_results.result.legacy.full_text` | Complete text content of the matching post. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].content.itemContent.tweet_results.result.legacy.created_at` | Timestamp indicating when the post was authored. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].content.itemContent.tweet_results.result.legacy.favorite_count` | Total number of likes received by the post. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].content.itemContent.tweet_results.result.legacy.retweet_count` | Total number of times the post has been reposted. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].content.itemContent.tweet_results.result.core.user_results.result.core.screen_name` | Username handle of the account that authored the post. |
| `data.search_by_raw_query.search_timeline.timeline.instructions[].entries[].content.itemContent.tweet_results.result.views.count` | Total number of views recorded for the post. |

### Notes

- Supported search_type values include Top, Latest, Media, People, and Lists.
- Pagination requires passing the bottom cursor value from the previous response while maintaining the same keyword and search_type.
- Matches can stem from quoted posts, linked article metadata, media, or account signals, meaning the exact keyword may not always appear directly in the post text.
- Setting need_format to true converts the nested GraphQL response into a simplified structure with explicit next and previous cursors.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/web-v2/search-timeline.json`](../../../../catalog/models/twitter/web-v2/search-timeline.json) · Store page: https://www.sandbase.ai/model/twitter/web-v2/search-timeline
