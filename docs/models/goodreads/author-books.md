# Goodreads Author Books API: pricing, parameters and code examples

`goodreads/author-books` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fauthor-books#inspect)

**Price:** about $0.01 per call · **Modes:** sync

An author's bibliography with ratings, most popular first.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fauthor-books#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fauthor-books#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/author-books", "author": "656983"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/author-books', {'author': '656983'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/author-books", {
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
	result, err := c.Run(ctx, "goodreads/author-books", sandbase.Params{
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

Same call via the path form: `POST /v1/api/goodreads/author-books` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; pass `next_page` from the previous call.  |
| `sort` | string |  | Default popularity.  |
| `author` | string | yes | A Goodreads author id or author URL (/author/show/ or /author/list/).  |

## Details

This API retrieves a paginated list of distinct books written by a Goodreads author, sorted by default by popularity. It requires an author identifier or profile URL and supports optional pagination and sort parameters.

### Use cases

- Fetch an author's complete bibliography sorted by popularity to display their most famous works.
- Identify top-rated titles by a specific writer using Goodreads rating counts and averages.
- Extract Goodreads book and work IDs for downstream lookups in metadata pipelines.
- Display cover images, edition counts, and original publication years for an author's catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/author-books" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author": "656983"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `author` | string | Yes | A Goodreads author id or author URL (/author/show/ or /author/list/). |
| `page` | number | No | 1-based page; pass `next_page` from the previous call. |
| `sort` | string | No | Default popularity. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author_id": 656983,
  "books": [
    {
      "authors": [
        {
          "author_id": 656983,
          "name": "J.R.R. Tolkien",
          "url": "https://www.goodreads.com/author/show/656983.J_R_R_Tolkien"
        }
      ],
      "average_rating": 4.3,
      "book_id": 5907,
      "editions_count": 1449,
      "image_url": "https://m.media-amazon.com/images/S/compressed.photo.goodreads.com/books/1546071216i/5907.jpg",
      "published_year": 1937,
      "ratings_count": 4696233,
      "title": "The Hobbit, or There and Back Again",
      "url": "https://www.goodreads.com/book/show/5907.The_Hobbit_or_There_and_Back_Again",
      "work_id": 1540236
    }
  ],
  "last_page": 40,
  "name": "J.R.R. Tolkien",
  "next_page": 2,
  "observed_at_ms": 1798333364384,
  "page": 1,
  "sort": "popularity",
  "url": "https://www.goodreads.com/author/list/656983"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `author_id` | The unique numerical identifier for the author on Goodreads. |
| `books[].book_id` | The Goodreads numerical identifier for the specific featured edition of the book. |
| `books[].work_id` | The Goodreads numerical identifier representing the overall work across all editions. |
| `books[].title` | The title of the book. |
| `books[].average_rating` | The mean user rating on Goodreads on a scale from 1.0 to 5.0. |
| `books[].ratings_count` | The total number of user ratings submitted for the book on Goodreads. |
| `books[].published_year` | The four-digit calendar year the work was originally published. |
| `books[].editions_count` | The total number of known editions published for this work. |
| `next_page` | The 1-based index number for the next page of results, or null if on the final page. |
| `last_page` | The highest available page number for the query, capped at 40 when using the default popularity sort. |

### Notes

- Accepts a Goodreads numeric author ID or a profile URL containing `/author/show/` or `/author/list/`.
- The default `popularity` sort returns 20 books per page up to a maximum of 40 pages (800 books).
- Pagination uses 1-based indexing; pass the returned `next_page` value to retrieve the subsequent batch.
- Use [goodreads/book](/apis/goodreads/book) to retrieve detailed metadata for any returned `book_id`.
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/author-books.json`](../../../catalog/models/goodreads/author-books.json) · Store page: https://www.sandbase.ai/model/goodreads/author-books
