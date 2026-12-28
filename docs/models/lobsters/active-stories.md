# Lobsters Active Stories API: pricing, parameters and code examples

`lobsters/active-stories` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Factive-stories#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

List active stories from Lobsters sorted by recent comments. Accepts an optional pagination token to retrieve subsequent pages.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Factive-stories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Factive-stories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/active-stories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/active-stories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/active-stories", {});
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
	result, err := c.Run(ctx, "lobsters/active-stories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/active-stories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 25 stories per page, in the active page's order; each…  |

## Details

This API returns stories from the Lobsters active page, ordered by recent comment activity. Each story includes its title, discussion URL, submitted external links, net score, comment count, and tags. Requests take an optional page token to browse through pages of 25 stories each.

### Use cases

- Track ongoing technical discussions with fresh comments across software engineering topics.
- Aggregate popular programming links and reader commentary into a developer feed.
- Monitor community interest in specific technologies by inspecting tags on active discussions.
- Identify trending open-source tools and articles receiving community engagement in real time.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/active-stories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 25 stories per page, in the active page's order; each page counts as one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "active_stories",
  "count": 25,
  "next_page_token": "pt1.GAzOPRnk6vOayFJvMPKa6QdhE1MIVtyM4DPh-h19zdaGLoDoO9PeLEqwSCarbVcamciaBco62OI6Mn-pMyxlKwbIr_Tx34wK_g0fSI86NbWtAHrbuEIiNEA5nBGEKQp_WnuB1Yem6lir_ynj5IVPJ-wDy...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lobsters",
  "results": [
    {
      "author_username": "jaypatelani",
      "collected_at": "2026-12-27T08:40:54+00:00",
      "comment_count": 1,
      "id": "cqrtcv",
      "links": [
        "https://yespress.io/netbsd"
      ],
      "platform": "lobsters",
      "posted_at": "2026-12-27T08:03:08+00:00",
      "rank": 1,
      "tags": [
        "netbsd"
      ],
      "title": "NetBSD The operating system that refuses to retire",
      "upvote_count": 0,
      "url": "https://lobste.rs/s/cqrtcv/netbsd_operating_system_refuses_retire"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].title` | The headline or title of the story. |
| `results[].url` | The URL of the story discussion page on Lobsters. |
| `results[].links[]` | External URLs linked within the story submission. |
| `results[].author_username` | The username of the account that posted the story. |
| `results[].comment_count` | The total number of comments on the story. |
| `results[].upvote_count` | The net score calculated as upvotes minus downvotes. |
| `results[].tags[]` | Category tags assigned to the story. |
| `results[].posted_at` | An ISO 8601 timestamp recording when the story was posted. |
| `next_page_token` | A token string passed back to request the next page of stories. |

### Notes

- Omit the page_token parameter on the initial request to fetch the first page.
- Each response returns up to 25 stories sorted in the platform's active order.
- Pass the next_page_token value into page_token for subsequent requests; the final page omits this token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/active-stories.json`](../../../catalog/models/lobsters/active-stories.json) · Store page: https://www.sandbase.ai/model/lobsters/active-stories
