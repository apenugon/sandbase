# Medium Following List API: pricing, parameters and code examples

`medium/following` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Ffollowing#inspect)

**Price:** $0.009291 per run in this example (actual price may vary) · **Modes:** sync

List the accounts that a specific Medium author follows using their username or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009291 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009291)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ffollowing#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ffollowing#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/following", "username": "medium"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/following', {'username': 'medium'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/following", {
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
	result, err := c.Run(ctx, "medium/following", sandbase.Params{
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

Same call via the path form: `POST /v1/api/medium/following` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A Medium username such as medium, with or without @, or a profile link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns the accounts followed by a designated Medium user, delivering profile information such as usernames, display names, follower counts, and biographies. It requires a Medium username or profile URL and supports cursor-based pagination to traverse the full list of followed accounts.

### Use cases

- Map the reading and following habits of influential Medium authors.
- Discover related content creators and publications within a specific niche.
- Analyze network connections and mutual follow relationships across accounts.
- Monitor changes in the accounts an industry leader chooses to follow over time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/following" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "medium"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A Medium username such as medium, with or without @, or a profile link. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "following",
  "count": 3,
  "next_page_token": "pt1.x1cm9B9a2N5I0YSxLHY3gPj1yHAMulbHpaqrXiD8_wU37d6BC5Fn8XKIG9ejZaCzvDkHpRpvoYvu3ZOmXIWQPNX7e4_P37lOuR-m2-MCKSbfpSdDAJk23EGW9B3bLc8u5PQ43z_EFVUFOJGR6MHtjxcnF...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "avatar_url": "https://miro.medium.com/v2/resize:fit:1200/1*L4PRnItQQO4uX0Nn1sRQAg.jpeg",
      "bio": "I̵̡̭̬̲̮̖͓͒̓́̔ b̧̛̲̱ͤ̍̑ͨ͛̚͜͞ù̱̜̱̹̦̰͍ͦͥ͛ͅi̯̰̥͎̠̓̐̒͐͘͢͠l̵̻̫̟̖̗̜̠̇̌̅̓ţ̶̢̨̩̟̞̫͉̤̏̋̌̒̂͋̄̚̕ ḩ̭̹̲̰͓̘̱̐͐ͭ͠ȩ̢̹̼̤͙̫̔̎̔̎͆r̨̭̻̺̙̯͈ͦͤͦ̽ͣe̫̤̪̠̙̅̊ͮ̇ͧ̚͜ 🙂 It was a good run",
      "display_name": "Jonathan Moody",
      "follower_count": 525,
      "following_count": 141,
      "id": "2ffb848dfdd1",
      "is_partner": true,
      "platform": "medium",
      "rank": 1,
      "total_count": 3,
      "url": "https://medium.com/@moody",
      "username": "moody"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].username` | The unique handle of the followed Medium account. |
| `results[].display_name` | The public display name on the user's Medium profile. |
| `results[].id` | The unique identifier of the followed user. |
| `results[].bio` | The short biography or description from the profile. |
| `results[].follower_count` | The total number of accounts following this user. |
| `results[].following_count` | The total number of accounts this user follows. |
| `results[].url` | The direct URL to the followed user's Medium profile. |
| `results[].is_partner` | A boolean indicating whether the author participates in the Medium Partner Program. |
| `next_page_token` | The pagination token required to access the subsequent page of followed accounts. |
| `pagination.has_more` | A boolean value indicating whether additional results exist. |

### Notes

- Usernames can be provided with or without a leading '@' character, or as a full profile URL.
- Each request returns up to 25 accounts per page.
- To retrieve subsequent pages, pass the returned next_page_token into the page_token parameter while keeping the username unchanged.
- The final page of results contains no next_page_token.

### Pricing

$0.009291 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/following.json`](../../../catalog/models/medium/following.json) · Store page: https://www.sandbase.ai/model/medium/following
