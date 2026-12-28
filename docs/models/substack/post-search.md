# Substack Post Search API: pricing, parameters and code examples

`substack/post-search` · data API · Substack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/substack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=substack%2Fpost-search#inspect)

**Price:** $0.002876 per run in this example (actual price may vary) · **Modes:** sync

Search public Substack posts across all publications by keyword. Returns matching articles with engagement metrics, excerpts, author details, and publication metadata.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.002876 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002876)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fpost-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fpost-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/post-search", "keyword": "ai"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('substack/post-search', {'keyword': 'ai'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("substack/post-search", {
  "keyword": "ai"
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
	result, err := c.Run(ctx, "substack/post-search", sandbase.Params{
		"keyword": "ai",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/substack/post-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to find in public posts across all of Substack, not limited to one publication, such as ai or semiconductor, up to 200 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with keyword unchanged. Pages hold up to 12 posts and each is one call; the last page has no…  |

## Details

This endpoint finds Substack posts across all publications that match a provided keyword string. It returns up to 12 results per page along with text previews, engagement numbers, and author profiles. Pass the returned pagination token to step through subsequent pages.

### Use cases

- Monitor mentions of specific topics, technologies, or industry keywords across newsletter publications.
- Identify top-performing Substack posts based on like counts, comment volumes, and repost metrics.
- Discover writers and niche publications covering specific subjects.
- Track competitor brands or product references within newsletter editorial content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/substack/post-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "ai"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in public posts across all of Substack, not limited to one publication, such as ai or semiconductor, up to 200 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with keyword unchanged. Pages hold up to 12 posts and each is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "post_search",
  "count": 7,
  "next_page_token": "pt1.K1GnUc7D7287S7IeDURmFhhKinp5Z9bYa-g0uNPFBhmsNn4s7X6cCK8BMVXcuVL_yB4BrMOf5Kx2PKgp-bjf5RKSaa9qUyuu-Dy_-bXrQLeCORJTCH-hR8Y0jyV3tgz8e2gy7O3QUOXq0oQauggG-aXIJ...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "substack",
  "results": [
    {
      "audience": "everyone",
      "author_name": "Tayla Burrell",
      "author_username": "taylaburrell",
      "collected_at": "2026-12-27T14:55:54+00:00",
      "comment_count": 33,
      "description": "The only 12-week program you need to go from \"I should do more with AI\" to \"AI is running my work and life\"",
      "id": "229071653",
      "image_url": "https://substack-post-media.s3.amazonaws.com/public/images/0aa65041-6259-472f-955a-91715ef5a1f7_1200x630.png",
      "like_count": 111,
      "platform": "substack",
      "post_type": "newsletter",
      "posted_at": "2026-12-23T21:01:31.572000+00:00",
      "publication_handle": "taylaburrell",
      "publication_id": "6200443",
      "publication_name": "Dangerously Educated",
      "publication_url": "https://taylaburrell.substack.com",
      "rank": 1,
      "repost_count": 9,
      "slug": "your-2027-ai-maxxing-roadmap-realistic",
      "subscriber_count": 29000,
      "subscriber_count_display": "29K+",
      "subtitle": "The only 12-week program you need to go from \"I should do more with AI\" to \"AI is running my work and life\"",
      "tags": [
        "Start here"
      ],
      "text": "Hello from Queenstown! I'm road-tripping around the South Island of New Zealand (my dad's home country) until about 2 January, so this one comes to you from ...",
      "title": "Your 2027 AI-Maxxing Roadmap (realistic edition)",
      "url": "https://taylaburrell.substack.com/p/your-2027-ai-maxxing-roadmap-realistic",
      "word_count": 3421
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of matching post items returned in the current page. |
| `next_page_token` | The opaque token to pass in the subsequent request to retrieve the next page of results. |
| `pagination.has_more` | Indicates whether additional pages of results are available. |
| `results[].title` | The headline of the Substack post. |
| `results[].text` | A short excerpt or snippet of the post body. |
| `results[].author_username` | The Substack handle of the post author. |
| `results[].publication_name` | The display name of the publication where the post appears. |
| `results[].like_count` | The total number of likes registered on the post. |
| `results[].repost_count` | The total number of times the post was restacked or reposted. |
| `results[].posted_at` | The timestamp when the post appeared online, in ISO 8601 format. |

### Notes

- Keywords can contain up to 200 characters.
- Each response delivers up to 12 post entries per page.
- Omit page_token on the initial call, then supply next_page_token with the original keyword to fetch the next set of results.
- The last page of results does not contain a next_page_token value.

### Pricing

$0.002876 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/substack/post-search.json`](../../../catalog/models/substack/post-search.json) · Store page: https://www.sandbase.ai/model/substack/post-search
