# Goodreads Author API: pricing, parameters and code examples

`goodreads/author` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fauthor#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Pass an author id or URL (book.authors[].author_id).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fauthor#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fauthor#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/author", "author": "656983"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/author', {'author': '656983'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/author", {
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
	result, err := c.Run(ctx, "goodreads/author", sandbase.Params{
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

Same call via the path form: `POST /v1/api/goodreads/author` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `author` | string | yes | A Goodreads author id (`656983`, `656983.J_R_R_Tolkien`) or author URL.  |

## Details

This API retrieves detailed author profile data from Goodreads, including biography, follower counts, life dates, genres, and overall rating statistics. It also returns the author's ten most popular books with their individual ratings and edition counts. Requests require a Goodreads author ID, combined slug-and-ID string, or complete author profile URL.

### Use cases

- Display author profiles and biographies inside digital reader applications.
- Retrieve an author's most popular titles and their publication years for catalog indexing.
- Track author engagement metrics such as total follower count and distinct works published.
- Populate biographical details including birth dates, death dates, and personal websites.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/author" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author": "656983"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `author` | string | Yes | A Goodreads author id (`656983`, `656983.J_R_R_Tolkien`) or author URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author_id": 656983,
  "average_rating": null,
  "birthplace": null,
  "born": null,
  "description": "John Ronald Reuel Tolkien: writer, artist, scholar, linguist. Known to millions around the world as the author of\nThe Lord of the Rings\n, Tolkien spent most ...",
  "died": null,
  "distinct_works": 810,
  "followers_count": 80825,
  "genres": [],
  "image_url": "https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/authors/1795089990i/656983._UX200_CR0,0,200,200_.jpg",
  "influences": [],
  "member_since": null,
  "name": "J.R.R. Tolkien",
  "observed_at_ms": 1798333216818,
  "ratings_count": null,
  "reviews_count": null,
  "top_books": [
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
  "url": "https://www.goodreads.com/author/show/656983.J_R_R_Tolkien",
  "website": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `author_id` | The unique numerical identifier assigned to the author on Goodreads. |
| `name` | The full display name of the author. |
| `description` | The complete biography text for the author as shown on their profile. |
| `distinct_works` | The total number of distinct published works attributed to the author. |
| `followers_count` | The number of Goodreads members currently following the author. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the profile data was captured. |
| `top_books[]` | A list containing up to ten of the author's most popular works. |
| `top_books[].book_id` | The unique Goodreads numerical identifier for the book. |
| `top_books[].average_rating` | The mean user rating for the book on a scale from 1.0 to 5.0. |
| `top_books[].ratings_count` | The total count of user ratings submitted for the book. |

### Notes

- The `author` parameter accepts numeric IDs (e.g., `656983`), ID with name slugs (e.g., `656983.J_R_R_Tolkien`), or full Goodreads profile URLs.
- If the main profile page cannot be retrieved, the response falls back to partial data where fields like `born`, `died`, `website`, `genres`, `influences`, and rating totals return as null.
- To retrieve the author's complete catalog beyond the top ten works, use [goodreads/author-books](/apis/goodreads/author-books).
- To find memorable lines written by the author, query [goodreads/quotes](/apis/goodreads/quotes) with their name.
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/author.json`](../../../catalog/models/goodreads/author.json) · Store page: https://www.sandbase.ai/model/goodreads/author
