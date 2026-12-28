# Douban User Profile Details API: pricing, parameters and code examples

`douban/user-info` · data API · Douban · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/douban.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=douban%2Fuser-info#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Look up public profile information for a Douban account using a profile URL, custom username, or numeric user ID.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fuser-info#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=douban%2Fuser-info#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/user-info", "url": "ahbei"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('douban/user-info', {'url': 'ahbei'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("douban/user-info", {
  "url": "ahbei"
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
	result, err := c.Run(ctx, "douban/user-info", sandbase.Params{
		"url": "ahbei",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/douban/user-info` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The user: a profile link (https://www.douban.com/people/ahbei/), or the user ID or custom profile name alone, such as ahbei or 1000001. Other forms are rejected.  |

## Details

This endpoint returns public account metadata, activity metrics, and collection totals for a target Douban user. It requires a profile link, unique username, or numeric ID in the url parameter. Output fields include follower counts, book marks, movie marks, and account registration dates.

### Use cases

- Auditing Douban creator follower metrics and activity levels for partner vetting.
- Tracking user collection totals across books, movies, and music albums.
- Extracting account registration dates and locations for user research.
- Resolving custom profile handles to permanent numeric user IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/douban/user-info" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "ahbei"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The user: a profile link (https://www.douban.com/people/ahbei/), or the user ID or custom profile name alone, such as ahbei or 1000001. Other forms are rejected. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_info",
  "platform": "douban",
  "results": {
    "avatar_url": "https://img3.doubanio.com/icon/up1000001-30.jpg",
    "book_count": 115,
    "collected_at": "2026-12-27T18:14:01+00:00",
    "created_at": "2006-01-09T13:12:47+00:00",
    "display_name": "阿北",
    "follower_count": 179666,
    "following_count": 301,
    "location": "北京",
    "movie_count": 218,
    "music_count": 24,
    "platform": "douban",
    "post_count": 1805,
    "review_count": 11,
    "url": "https://www.douban.com/people/1000001/",
    "user_id": "1000001",
    "username": "ahbei"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.user_id` | The unique numeric identifier of the Douban account. |
| `results.username` | The custom profile handle configured by the user. |
| `results.display_name` | The public display name shown on the user's profile. |
| `results.follower_count` | The total number of accounts following this user. |
| `results.following_count` | The total number of accounts this user follows. |
| `results.book_count` | The total number of books marked by the user. |
| `results.movie_count` | The total number of movies marked by the user. |
| `results.music_count` | The total number of music albums marked by the user. |
| `results.created_at` | The timestamp indicating when the user account was registered. |

### Notes

- The url parameter accepts full profile links, standalone numeric user IDs, or custom profile handles.
- Invalid user handles, non-profile paths, or unrecognized URL structures are rejected.
- All metrics reflect public profile values captured at the collection timestamp.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/douban/user-info.json`](../../../catalog/models/douban/user-info.json) · Store page: https://www.sandbase.ai/model/douban/user-info
