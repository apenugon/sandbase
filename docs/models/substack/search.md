# Substack Newsletter Search API: pricing, parameters and code examples

`substack/search` · data API · Substack · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/substack.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=substack%2Fsearch#inspect)

**Price:** $0.002084–$0.006252 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Search Substack newsletters and creator profiles using a keyword query.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=30 | 0.006252 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(30.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=substack%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "substack/search", "keyword": "climate"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('substack/search', {'keyword': 'climate'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("substack/search", {
  "keyword": "climate"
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
	result, err := c.Run(ctx, "substack/search", sandbase.Params{
		"keyword": "climate",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/substack/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 30 (default 10). Billed per block of 10 rows. default `10`; range 1–30 |
| `keyword` | string | yes | Specifies the discovery query string for locating Substack newsletters and publications. It does not perform full-text searches across post bodies.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns matching Substack newsletters and author profiles based on a query term. It provides names, URLs, biography summaries, and audience metrics when available. Search terms evaluate profile handles and titles rather than post body contents.

### Use cases

- Discover relevant newsletters and creators in specific industry niches.
- Collect newsletter web links and custom domains for research.
- Track audience volume estimates across thematic categories.
- Build an index of creator profiles aligned with target topics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/substack/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "climate"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | Specifies the discovery query string for locating Substack newsletters and publications. It does not perform full-text searches across post bodies. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 30 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "search",
  "count": 9,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "substack",
  "results": [
    {
      "author_name": "Climate Capital",
      "author_username": "climatecap",
      "avatar_url": "https://substack-post-media.s3.amazonaws.com/public/images/c2f99b3a-9219-4bc8-84ae-9af1ad64e890_196x200.jpeg",
      "bio": "a community for climate-impact investors",
      "id": "1998749",
      "name": "Climate Capital",
      "platform": "substack",
      "url": "https://substack.com/@climatecap"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Number of results returned on the current page. |
| `next_page_token` | Pagination token used to retrieve the next set of results. |
| `pagination.has_more` | Indicates whether additional results remain. |
| `results[].id` | Unique numeric identifier for the profile or newsletter. |
| `results[].name` | Title of the newsletter or display name of the user. |
| `results[].author_username` | Substack username handle associated with the account. |
| `results[].bio` | Biographical summary or description text from the profile. |
| `results[].url` | Web address for the newsletter or profile page. |
| `results[].subscriber_count` | Estimated total number of subscribers. |
| `results[].subscriber_count_display` | Formatted label representing the subscriber range. |

### Notes

- The keyword parameter searches newsletter names and author handles, not post body text.
- The limit parameter accepts values from 1 to 30, defaulting to 10.
- Pass next_page_token into page_token to fetch subsequent pages; tokens remain valid for 24 hours.
- Fields like subscriber_count, custom_domain, and cover_url only appear on profiles that display them.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 30 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/substack/search.json`](../../../catalog/models/substack/search.json) · Store page: https://www.sandbase.ai/model/substack/search
