# Medium Author Followers API: pricing, parameters and code examples

`medium/followers` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Ffollowers#inspect)

**Price:** $0.009291 per run in this example (actual price may vary) · **Modes:** sync

List accounts that follow a specified Medium author or publication using their username or profile URL.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009291 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009291)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ffollowers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Ffollowers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/followers", "username": "medium"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/followers', {'username': 'medium'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/followers", {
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
	result, err := c.Run(ctx, "medium/followers", sandbase.Params{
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

Same call via the path form: `POST /v1/api/medium/followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `username` | string | yes | A Medium username such as medium, with or without @, or a profile link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns profiles of accounts following a targeted Medium author, providing profile details and follower metrics. It requires a Medium username or profile link as input. Each page yields up to 25 follower records alongside a token to access subsequent pages.

### Use cases

- Analyze audience demographics and follower engagement for Medium authors.
- Identify influential accounts that follow a specific publication or profile.
- Monitor growth and audience trends for content creators over time.
- Export follower records into community management databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/followers" \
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
  "action": "followers",
  "count": 21,
  "next_page_token": "pt1.GGpKDu1_7WDOkz2b3u61vp6Sljpu5Ucc52-SrdQK1OvxpMcS1TBPbY06OIBpNMVvLnfAGtMuH_gJP_TT2evGfVNLxcMB7NMSeyHjyHD1lDbu3-yYTI_W6xcWiiQTSZaVeof_AMPl9nGPIlwMmbuejgRiX...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "avatar_url": "https://miro.medium.com/v2/resize:fit:1200/0*miYkSGjjX62IqUB6",
      "display_name": "Andrewjamba",
      "follower_count": 33,
      "following_count": 3,
      "id": "000017ae1bef",
      "is_partner": true,
      "platform": "medium",
      "rank": 1,
      "total_count": 1527006,
      "url": "https://medium.com/@andrewjamba41",
      "username": "andrewjamba41"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of follower profiles returned in the current page. |
| `next_page_token` | Cursor string passed into page_token to fetch the next page of results. |
| `pagination.has_more` | True if additional pages of followers are available. |
| `results[].id` | Unique alphanumeric identifier of the follower account. |
| `results[].username` | Handle of the follower account. |
| `results[].display_name` | Public name displayed on the follower profile. |
| `results[].bio` | Biography text listed on the follower profile. |
| `results[].follower_count` | Total count of accounts following this user. |
| `results[].is_partner` | Boolean flag showing if the user is in the Medium Partner Program. |
| `results[].total_count` | Total follower count of the queried author. |

### Notes

- The username parameter accepts a standard handle with or without the @ symbol, or a complete profile URL.
- To access subsequent pages, pass next_page_token as page_token with all other parameters unchanged.
- Each page contains up to 25 follower accounts, and the final page omits next_page_token.

### Pricing

$0.009291 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/followers.json`](../../../catalog/models/medium/followers.json) · Store page: https://www.sandbase.ai/model/medium/followers
