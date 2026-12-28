# Goodreads Quotes API: pricing, parameters and code examples

`goodreads/quotes` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fquotes#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Pass exactly one of `book` (id, URL or ISBN) or `author` (id or URL).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fquotes#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fquotes#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/quotes", "author": "656983"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/quotes', {'author': '656983'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/quotes", {
  "author": "656983"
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
	result, err := c.Run(ctx, "goodreads/quotes", sandbase.Params{
		"author": "656983",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/goodreads/quotes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `book` | string |  | A Goodreads book id (`5907`, `5907.The_Hobbit`), a book URL (`https://www.goodreads.com/book/show/5907.The_Hobbit`, `/book/isbn/<isbn>`) or an ISBN-10/ISBN-13 (Goodreads resolves an ISBN to that edition's page).  |
| `page` | number |  | 1-based page; pass `next_page` from the previous call.  |
| `author` | string |  | A Goodreads author id or author URL.  |

## Details

This API retrieves quotes attributed to a specific author or associated with a Goodreads book work, sorted by popularity with 30 results per page. It returns quote text, like counts, thematic tags, and book attribution data alongside pagination cursors. Requests require either an author identifier/URL or a book identifier, URL, or ISBN.

### Use cases

- Display top-rated quotes and excerpts on an author biography page.
- Fetch memorable lines and citations for a specific book title.
- Build a search or recommendation feature based on user-assigned quote tags.
- Track quote popularity and engagement metrics across an author's catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/quotes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author": "656983"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `author` | string | No | A Goodreads author id or author URL. |
| `book` | string | No | A Goodreads book id (`5907`, `5907.The_Hobbit`), a book URL (`https://www.goodreads.com/book/show/5907.The_Hobbit`, `/book/isbn/<isbn>`) or an ISBN-10/ISBN-13 (Goodreads resolves an ISBN to that edition's page). |
| `page` | number | No | 1-based page; pass `next_page` from the previous call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author_id": 656983,
  "next_page": 2,
  "observed_at_ms": 1798333498246,
  "page": 1,
  "quotes": [
    {
      "author": "J.R.R. Tolkien",
      "book": {
        "title": "The Fellowship of the Ring",
        "url": "https://www.goodreads.com/work/quotes/3204327",
        "work_id": 3204327
      },
      "like_count": 58441,
      "quote_id": 229,
      "tags": [
        "frost"
      ],
      "text": "All that is gold does not glitter,\nNot all those who wander are lost;\nThe old that is strong does not wither,\nDeep roots are not reached by the frost.\nFrom t...",
      "url": "https://www.goodreads.com/quotes/229-all-that-is-gold-does-not-glitter-not-all-those"
    }
  ],
  "title": "J.R.R. Tolkien",
  "total_count": 6916,
  "type": "author",
  "url": "https://www.goodreads.com/author/quotes/656983.J_R_R_Tolkien"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `author_id` | The unique numerical identifier for the author on Goodreads. |
| `total_count` | The total number of quotes found for the requested author or book. |
| `next_page` | The 1-based page number to pass in the subsequent request, or null if on the last page. |
| `quotes[].quote_id` | The unique Goodreads numerical identifier for the specific quote. |
| `quotes[].text` | The full body text of the quote. |
| `quotes[].like_count` | The total number of likes the quote has received on Goodreads. |
| `quotes[].tags[]` | Categorical tags and topics assigned to the quote by Goodreads users. |
| `quotes[].book.work_id` | The Goodreads work identifier for the book containing the quote. |
| `quotes[].book.title` | The title of the book where the quote appears. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the data was retrieved. |

### Notes

- Provide exactly one target parameter per call: either `author` (ID or URL) or `book` (ID, URL, or ISBN-10/13).
- Pagination uses 1-based indexing via the `page` parameter; retrieve subsequent sets using the `next_page` value from the response.
- If a book quote request is blocked, the response includes the author ID to query author quotes directly.
- To look up book details or author metadata before fetching quotes, refer to [goodreads/book](/apis/goodreads/book) or [goodreads/author](/apis/goodreads/author).
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/quotes.json`](../../../catalog/models/goodreads/quotes.json) · Store page: https://www.sandbase.ai/model/goodreads/quotes
