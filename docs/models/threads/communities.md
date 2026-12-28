# Threads Communities API: pricing, parameters and code examples

`threads/communities` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/threads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fcommunities#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

List ranked topic communities on Threads along with member counts, icons, and rankings using page-based navigation tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fcommunities#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fcommunities#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/communities"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/communities', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/communities", {});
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
	result, err := c.Run(ctx, "threads/communities", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/communities` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 20 communities and is one call. Tokens…  |

## Details

This endpoint returns popular and ranked community hubs on Threads with metadata such as subscriber numbers and tag identifiers. Requests accept an optional pagination token to browse through sequential pages of results.

### Use cases

- Identify the largest and most active topic communities across Threads.
- Track community subscriber sizes and relative ranking positions over time.
- Discover high-traffic niche hubs for audience and market research.
- Populate external directories with curated Threads community listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/communities" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page holds up to 20 communities and is one call. Tokens last 24 hours; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "communities",
  "count": 20,
  "next_page_token": "pt1.DhbxOzPHmrJnFKJk_w8jomMKiro_8bljLDgYpJSS2MiEGk7TY8PFAnm7__uXj3mN8rZ3qerAvklAwW3mmAjfdORpGsIkOW9sYtH3BzT2zqRkRYXajuFZIFYMfO4Fy0ai5aXP0v8SNRS9UQCcXg7N4wCzc...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "threads",
  "results": [
    {
      "display_name": "Business Threads",
      "icon_url": "https://scontent.xx.fbcdn.net/v/t1.6435-9/723727983_18397556209083069_3760217356463312383_n.png?_nc_cat=1&ccb=1-7&_nc_sid=b55947&_nc_ohc=Rra_FibpTvkQ7kNvwGlE...",
      "id": "18277495162083069",
      "member_count": 469869,
      "name": "businessthreads",
      "platform": "threads",
      "rank": 1,
      "url": "https://www.threads.com/search?q=businessthreads&serp_type=tags&tag_id=18277495162083069"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numerical identifier for the community tag. |
| `results[].name` | The system handle or tag slug representing the community. |
| `results[].display_name` | The human-readable title of the community. |
| `results[].member_count` | The total number of users joined or participating in the community. |
| `results[].rank` | The numeric position of the community within the listing. |
| `results[].icon_url` | The direct web address of the community avatar image. |
| `results[].url` | The web URL pointing to the community search and topic page on Threads. |
| `next_page_token` | The pagination token required to fetch the next set of results. |
| `pagination.has_more` | Indicates whether additional pages of communities are available. |

### Notes

- Omit page_token on the initial request to fetch the first page.
- Each page yields up to 20 community records.
- Page tokens remain valid for 24 hours, and the final page omits next_page_token.
- The online_count metric may be absent from individual community objects.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/communities.json`](../../../catalog/models/threads/communities.json) · Store page: https://www.sandbase.ai/model/threads/communities
