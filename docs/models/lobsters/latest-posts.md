# Lobsters Latest Posts API: pricing, parameters and code examples

`lobsters/latest-posts` · data API · Lobsters · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lobsters.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lobsters%2Flatest-posts#inspect)

**Price:** $0.001188 per run in this example (actual price may vary) · **Modes:** sync

List recent story submissions from the Lobsters newest feed in chronological site order using optional pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Flatest-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lobsters%2Flatest-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/latest-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lobsters/latest-posts', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lobsters/latest-posts", {});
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
	result, err := c.Run(ctx, "lobsters/latest-posts", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lobsters/latest-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page_token` | string |  | Page token for trending, latest_posts and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping tag the same on tag_posts. Pages hold up to 25…  |

## Details

This endpoint returns recent submissions from the Lobsters newest page, returning 25 stories per call. Each entry includes submission titles, external links, discussion URLs, net votes, comments count, submitter usernames, and topic tags. The first call accepts an empty object, and subsequent calls use a page token to load older stories.

### Use cases

- Monitor fresh developer discussions and link submissions in real time.
- Archive newly posted software engineering articles and associated metadata.
- Aggregate external engineering blog links into an automated reading list.
- Track submission frequency across specific topic tags as posts appear.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lobsters/latest-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page_token` | string | No | Page token for trending, latest_posts and tag_posts. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, keeping tag the same on tag_posts. Pages hold up to 25 stories and each is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "latest_posts",
  "count": 25,
  "next_page_token": "pt1.vrEL95k5GpnstynsyyZ_C85AkaOenOGv6LU9Ier6WnCGaP5-OF_Kl6K-6ZHnBuCFc2_eEs4VXxlR7mMbsJtAicuFyIhlVacpkxO-oBX2zOrPSK-F2lmwDibKoClotdmJHcoYWXQeHpcQO0za00kGVJk_6...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lobsters",
  "results": [
    {
      "author_username": "herabit",
      "collected_at": "2026-12-27T08:40:50+00:00",
      "comment_count": 0,
      "id": "e7py4w",
      "links": [
        "https://txt.ltdk.xyz/rusts-llm-policy-doesnt-work/"
      ],
      "platform": "lobsters",
      "posted_at": "2026-12-27T08:19:01+00:00",
      "rank": 1,
      "tags": [
        "ai"
      ],
      "title": "Rust’s LLM policy doesn’t work",
      "upvote_count": 1,
      "url": "https://lobste.rs/s/e7py4w/rust_s_llm_policy_doesn_t_work"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of story results returned on the current page. |
| `next_page_token` | Opaque string token to provide as page_token in the subsequent call to load the next page. |
| `pagination.has_more` | Boolean indicator showing if more pages of stories are available. |
| `results[].id` | Unique short identifier of the Lobsters story. |
| `results[].title` | Headline title of the submission. |
| `results[].url` | Direct URL to the story's comment and discussion thread on Lobsters. |
| `results[].links[]` | External web addresses submitted with the story. |
| `results[].author_username` | Username of the Lobsters account that submitted the story. |
| `results[].upvote_count` | Net score calculated by subtracting downvotes from upvotes. |
| `results[].tags[]` | Categorical labels applied to the submission. |

### Notes

- Leave out page_token for the initial request to start from the newest stories.
- Pass next_page_token back as page_token to fetch following pages; the final page excludes this token.
- Each response contains up to 25 story records.

### Pricing

$0.001188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lobsters/latest-posts.json`](../../../catalog/models/lobsters/latest-posts.json) · Store page: https://www.sandbase.ai/model/lobsters/latest-posts
