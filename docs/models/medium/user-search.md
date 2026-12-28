# Medium Author Search API: pricing, parameters and code examples

`medium/user-search` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fuser-search#inspect)

**Price:** $0.003708 per run in this example (actual price may vary) · **Modes:** sync

Search for Medium authors matching a query keyword. Returns author profiles with follower counts, biographies, and usernames.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.003708 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.003708)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fuser-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fuser-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/user-search", "keyword": "design"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/user-search', {'keyword': 'design'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/user-search", {
  "keyword": "design"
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
	result, err := c.Run(ctx, "medium/user-search", sandbase.Params{
		"keyword": "design",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/user-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to find in authors, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint finds Medium authors based on a search term up to 100 characters. Each response delivers up to 10 author profiles including bio details, follower counts, and account handles. Subsequent pages are accessible by passing the next page token back into the request.

### Use cases

- Identify relevant industry experts and bloggers on Medium for outreach campaigns.
- Monitor creator follower metrics and growth within specific subject niches.
- Discover author usernames to feed into user post retrieval endpoints.
- Build directory listings of subject-matter specialists based on search keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/user-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "design"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in authors, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_search",
  "count": 10,
  "next_page_token": "pt1.KMAYAenlB8OjEkXKDQ0OiIftaK4qwC0ArHeyymaMYH22bZmQzakd4COR6Q5xG3X8x1BD1AjB2WVPAizP341cU4RgnLcpIZv3SAC52fn6MzsgjQApfhAH1aQlbDxeR7OxgRwHy2Xu9jSc7cbkp95ik3c-F...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "avatar_url": "https://miro.medium.com/v2/resize:fit:1200/2*j8sYEQJyx67U7eCiAKNgmg.jpeg",
      "bio": "For Web Designers And Developers. Follow us @cssawards for beautiful websites! www.designmag.io",
      "display_name": "Design Magazine",
      "follower_count": 8934,
      "following_count": 7,
      "id": "a5693706e861",
      "is_partner": true,
      "platform": "medium",
      "rank": 1,
      "url": "https://medium.com/@designmag",
      "username": "designmag"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].username` | The unique handle of the author profile. |
| `results[].display_name` | The public name shown on the author's profile. |
| `results[].bio` | The biography text displayed on the author's profile. |
| `results[].follower_count` | The total number of users following this author. |
| `results[].following_count` | The total number of accounts this author follows. |
| `results[].is_partner` | Indicates whether the author belongs to the Medium Partner Program. |
| `results[].avatar_url` | Direct link to the author's profile picture. |
| `next_page_token` | The string value to pass as page_token to fetch the next set of results. |
| `pagination.has_more` | Indicates whether additional pages of results remain available. |

### Notes

- The keyword parameter accepts query strings up to 100 characters.
- Results return 10 authors per page up to a maximum limit of 20 pages.
- Leave out page_token for the first request, then supply next_page_token for subsequent pages.
- The final page of results contains no next_page_token.

### Pricing

$0.003708 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/user-search.json`](../../../catalog/models/medium/user-search.json) · Store page: https://www.sandbase.ai/model/medium/user-search
