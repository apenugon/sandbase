# Wikipedia Category Members API: pricing, parameters and code examples

`wikipedia/category-members` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Fcategory-members#inspect)

**Price:** $0.129583 per run in this example (actual price may vary) · **Modes:** sync

List articles and subcategories belonging to a specified Wikipedia category.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.129583 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.129583)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Fcategory-members#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Fcategory-members#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/category-members", "category": "Singapore"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/category-members', {'category': 'Singapore'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/category-members", {
  "category": "Singapore"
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
	result, err := c.Run(ctx, "wikipedia/category-members", sandbase.Params{
		"category": "Singapore",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/category-members` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string | yes | A Wikipedia category name for category_members, such as Singapore, with or without the Category: prefix; a subcategory row's title can be passed back as it is.  |
| `language` | string |  | Wikipedia language code, such as en, zh, ja, de, fr or simple; English (en) when left out. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 50 members per page; each page counts as one call, and…  |

## Details

This endpoint returns the members of a specific Wikipedia category, separating them into articles and subcategories. It requires a category name and optionally accepts a language code and pagination token. Each page provides up to 50 entries.

### Use cases

- Discover all subcategories under a broad topic to map knowledge hierarchies.
- Collect article titles and URLs associated with a specific subject.
- Traverse nested categories programmatically by feeding subcategory titles into subsequent queries.
- Extract page IDs for entity resolution and corpus construction.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/category-members" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "Singapore"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | A Wikipedia category name for category_members, such as Singapore, with or without the Category: prefix; a subcategory row's title can be passed back as it is. |
| `language` | string | No | Wikipedia language code, such as en, zh, ja, de, fr or simple; English (en) when left out. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Up to 50 members per page; each page counts as one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_members",
  "count": 27,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "wikipedia",
  "results": [
    {
      "collected_at": "2026-12-27T15:00:16+00:00",
      "id": "27318",
      "language": "en",
      "platform": "wikipedia",
      "rank": 1,
      "title": "Singapore",
      "type": "article",
      "url": "https://en.wikipedia.org/wiki/Singapore"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of items returned in the current page. |
| `next_page_token` | The pagination token for retrieving the next page of results, or null if no further pages exist. |
| `pagination.has_more` | Indicates whether additional pages of members remain to be fetched. |
| `results[].id` | The unique Wikipedia page identifier. |
| `results[].title` | The title of the article, portal, or subcategory. |
| `results[].type` | The item classification, indicating whether the entry is an article or a subcategory. |
| `results[].url` | The direct web address of the Wikipedia page. |
| `results[].rank` | The sequential order position of the item within the response page. |

### Notes

- The category parameter accepts names with or without the 'Category:' prefix.
- A subcategory title from the results can be passed directly as the category parameter in subsequent calls.
- Responses return up to 50 members per page; pass next_page_token into page_token to fetch additional records.
- The language parameter defaults to English ('en') when omitted.

### Pricing

$0.129583 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/category-members.json`](../../../catalog/models/wikipedia/category-members.json) · Store page: https://www.sandbase.ai/model/wikipedia/category-members
