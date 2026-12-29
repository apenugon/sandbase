# Twitter User Reposts API: pricing, parameters and code examples

`twitter/user-reposts` · data API · Twitter · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/twitter.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=twitter%2Fuser-reposts#inspect)

**Price:** variable (reference: $0.0012) · **Modes:** sync

List tweets reposted by a specified Twitter account in reverse chronological order. Returns original tweet details, author information, engagement counts, and repost timestamps.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.0012**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fuser-reposts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=twitter%2Fuser-reposts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "twitter/user-reposts", "handle": "elonmusk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('twitter/user-reposts', {'handle': 'elonmusk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("twitter/user-reposts", {
  "handle": "elonmusk"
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
	result, err := c.Run(ctx, "twitter/user-reposts", sandbase.Params{
		"handle": "elonmusk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/twitter/user-reposts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page.  |
| `handle` | string | yes | Twitter/X handle without the leading @.  |

## Details

This API retrieves posts reposted by a designated Twitter account, ordered from newest to oldest repost. Each record contains the original post text, author profile details, engagement metrics, and the repost timestamp. The endpoint requires an account handle and accepts an optional cursor for pagination.

### Use cases

- Track external content and discussions amplified by an industry influencer.
- Monitor competitor accounts to analyze what third-party news and opinions they endorse.
- Collect curated links and expert commentary shared by research profiles.
- Audit an organization's profile to review previously shared external posts for policy compliance.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/twitter/user-reposts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "elonmusk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Twitter/X handle without the leading @. |
| `cursor` | string | No | Opaque pagination cursor from a previous response's nextCursor. Omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "nextCursor": "cur_xJ4kaCPVZNotk7s1OtPEWg",
    "tweets": [
      {
        "authorHandle": "GoatMilkonTap",
        "authorId": "2062949217459449856",
        "authorImage": "https://pbs.twimg.com/profile_images/2135135444060766208/tUIkYlE1_normal.jpg",
        "authorName": "Goat Milk on Tap",
        "bookmarks": 18,
        "conversationId": "2136982551881527329",
        "createdUtc": 1798331410,
        "id": "2136982940852933101",
        "isPinned": null,
        "isReply": true,
        "lang": "en",
        "likes": 949,
        "media": [],
        "quotes": 7,
        "replies": 95,
        "repostId": "2137041310049558887",
        "repostedUtc": 1798345327,
        "retweets": 43,
        "source": null,
        "text": "@alexandr_wang Maybe x really is the new LinkedIn.",
        "url": "https://x.com/GoatMilkonTap/status/2136982940852933101",
        "views": 113582
      }
    ]
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the specified account was located. |
| `data.nextCursor` | Pagination token used to fetch the next page of results. |
| `data.tweets[].id` | Unique identifier of the original post. |
| `data.tweets[].repostId` | Unique identifier representing the repost event. |
| `data.tweets[].repostedUtc` | Unix timestamp in seconds indicating when the post was reposted. |
| `data.tweets[].authorHandle` | Username of the account that authored the original post. |
| `data.tweets[].text` | Text body of the original post. |
| `data.tweets[].likes` | Total number of likes on the original post. |
| `data.tweets[].views` | Total view count for the original post. |

### Notes

- Provide the handle parameter without a leading @ symbol.
- Pass the string from data.nextCursor into the cursor parameter to retrieve the next set of results.
- All time values, including createdUtc and repostedUtc, are provided as Unix epoch timestamps in seconds.

### Pricing

Billed at the data source's reported cost for the call, at most $0.0012 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/twitter/user-reposts.json`](../../../catalog/models/twitter/user-reposts.json) · Store page: https://www.sandbase.ai/model/twitter/user-reposts
