# Wikipedia Article Search API: pricing, parameters and code examples

`wikipedia/article-search` · data API · Wikipedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/wikipedia.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=wikipedia%2Farticle-search#inspect)

**Price:** $0.11975 per run in this example (actual price may vary) · **Modes:** sync

Search Wikipedia articles matching a keyword across language editions and get snippets, URLs, word counts, and relevance ranks.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.11975 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.11975)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Farticle-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=wikipedia%2Farticle-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wikipedia/article-search", "keyword": "Singapore"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('wikipedia/article-search', {'keyword': 'Singapore'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("wikipedia/article-search", {
  "keyword": "Singapore"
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
	result, err := c.Run(ctx, "wikipedia/article-search", sandbase.Params{
		"keyword": "Singapore",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/wikipedia/article-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `keyword` | string | yes | The words to search for in article_search, such as Singapore or Albert Einstein, up to 200 characters, searched in the language edition.  |
| `language` | string |  | Wikipedia language code, such as en, zh, ja, de, fr or simple; English (en) when left out. Other forms are rejected.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 articles per page; each page counts as one call, and the…  |

## Details

This API retrieves Wikipedia articles matching a query string ordered by site relevance. It requires a search keyword and supports filtering by specific language editions. Each page returns up to 20 results with plain-text excerpts, article identifiers, and word counts.

### Use cases

- Retrieve Wikipedia page links and summaries for entity linking in data pipelines.
- Compare total article counts for specific topics across different language editions.
- Gather article lengths and timestamps to evaluate documentation depth on given subjects.
- Display background reference snippets in research or education tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/wikipedia/article-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"keyword": "Singapore"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | Yes | The words to search for in article_search, such as Singapore or Albert Einstein, up to 200 characters, searched in the language edition. |
| `language` | string | No | Wikipedia language code, such as en, zh, ja, de, fr or simple; English (en) when left out. Other forms are rejected. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. 20 articles per page; each page counts as one call, and the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "article_search",
  "count": 20,
  "next_page_token": "pt1.uHZ15ywdvkYWlzaltCWFgL0jezd7JoxXp18fU8grb-_Vuz4pskFlO4YA3aWo9Jnx4jYndDduDwe8_argj8i21c_vcpAe7Mci-FIa_mzI7sk2b8meaYuE25Bgbk7J_WrbV4Yx8AafRHrD0L3GC_Mkay5Qw...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "wikipedia",
  "results": [
    {
      "collected_at": "2026-12-27T15:00:12+00:00",
      "excerpt": "Singapore, officially the Republic of Singapore, is an island country and city-state in Southeast Asia. Its territory comprises a main island, over 60",
      "id": "27318",
      "language": "en",
      "platform": "wikipedia",
      "rank": 1,
      "title": "Singapore",
      "total_count": 137631,
      "updated_at": "2026-12-22T02:56:10+00:00",
      "url": "https://en.wikipedia.org/wiki/Singapore",
      "word_count": 27942
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique Wikipedia page identifier. |
| `results[].title` | The title of the Wikipedia article. |
| `results[].url` | The direct web address of the article. |
| `results[].excerpt` | A plain-text snippet showing query matches from the article content. |
| `results[].word_count` | The total word count of the article text. |
| `results[].rank` | The relevance position of the article in the search results. |
| `results[].total_count` | The overall number of matching articles reported by Wikipedia for the query. |
| `results[].updated_at` | The timestamp when the article was last modified. |
| `next_page_token` | A pagination string to provide as page_token to fetch the next set of results. |

### Notes

- The keyword parameter accepts query strings up to 200 characters.
- Language defaults to en when omitted; valid codes include zh, ja, de, fr, or simple.
- Each request returns up to 20 articles ordered by site relevance.
- To retrieve the next page, pass next_page_token into page_token while keeping other parameters identical.

### Pricing

$0.11975 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/wikipedia/article-search.json`](../../../catalog/models/wikipedia/article-search.json) · Store page: https://www.sandbase.ai/model/wikipedia/article-search
