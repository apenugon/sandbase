# Medium Publication Search API: pricing, parameters and code examples

`medium/publication-search` · data API · Medium · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/medium.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=medium%2Fpublication-search#inspect)

**Price:** $0.045 per run in this example (actual price may vary) · **Modes:** sync

Search Medium publications by keyword and retrieve matching publication profiles, subscriber counts, and identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fpublication-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=medium%2Fpublication-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/publication-search", "keyword": "data science"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('medium/publication-search', {'keyword': 'data science'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("medium/publication-search", {
  "keyword": "data science"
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
	result, err := c.Run(ctx, "medium/publication-search", sandbase.Params{
		"keyword": "data science",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/medium/publication-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | Words to find in publications, up to 100 characters.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint retrieves Medium publications matching a specified search query. It returns up to 10 publications per call along with follower counts, creator details, and publication slugs. Further results can be fetched sequentially using pagination tokens for up to 20 pages.

### Use cases

- Find niche publications on Medium to discover relevant reader communities.
- Monitor competitor subscriber counts and rankings across industry keywords.
- Retrieve publication slugs to feed into publication detail lookup endpoints.
- Evaluate media outlets and independent editorial channels for targeted outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/medium/publication-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "data science"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Words to find in publications, up to 100 characters. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "publication_search",
  "count": 10,
  "next_page_token": "pt1.Ut70bV6dYv6CnQtQrkskOzm3DZRlbs71eQHBBIOk7APs_qBbf_RbWouzD5gut0SoVVE3xGF2HIvKtKK9lcOQnrI2_mnTpRk70cLDwqeKUzlTAaL2P4NlUbDrZm_OZDcDtxbDlXS-8t7cjTGzqNOQewNgc...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "medium",
  "results": [
    {
      "avatar_url": "https://miro.medium.com/v2/resize:fit:1200/1*5goNsVIVlfIQUtjSpJR7Kw.png",
      "creator_id": "d85aa1e0075c",
      "creator_name": "Tina Sharma",
      "creator_username": "itinasharma",
      "id": "7e9eeeddce55",
      "name": "The AI Cartographer",
      "platform": "medium",
      "rank": 1,
      "slug": "theaicartographer",
      "subscriber_count": 33,
      "tagline": "Explaining the ‘WHY’ behind AI Concepts",
      "text": "Explaining the ‘WHY’ behind AI Concepts",
      "url": "https://medium.com/theaicartographer"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of publications returned in the current response. |
| `next_page_token` | Token to supply as page_token in the next request to view subsequent results. |
| `pagination.has_more` | Indicates whether additional pages of results remain. |
| `results[].id` | Unique identifier of the publication. |
| `results[].name` | Display title of the publication. |
| `results[].slug` | Identifier used in publication URLs and detail query parameters. |
| `results[].subscriber_count` | Total number of users following the publication. |
| `results[].creator_username` | Username of the account that owns the publication. |
| `results[].url` | Direct URL to the publication homepage or custom domain. |
| `results[].tagline` | Short subtitle or description configured for the publication. |

### Notes

- The keyword parameter accepts a text string up to 100 characters in length.
- Leave page_token out for the first request, then pass next_page_token into page_token to advance.
- Each call yields up to 10 results, with a maximum pagination depth of 20 pages.
- The last page of results contains no next_page_token.

### Pricing

$0.045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/medium/publication-search.json`](../../../catalog/models/medium/publication-search.json) · Store page: https://www.sandbase.ai/model/medium/publication-search
