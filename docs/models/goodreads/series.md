# Goodreads Series API: pricing, parameters and code examples

`goodreads/series` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fseries#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Reading order and ratings across a series.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fseries#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fseries#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/series", "series": "66175"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/series', {'series': '66175'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/series", {
  "series": "66175"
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
	result, err := c.Run(ctx, "goodreads/series", sandbase.Params{
		"series": "66175",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/goodreads/series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `series` | string | yes | A Goodreads series id (`66175`, `66175-middle-earth`) or series URL.  |

## Details

Returns metadata and the reading order for a Goodreads book series. Given a series identifier or URL, the response includes series-level work counts and descriptions alongside an ordered list of books with their position labels, author details, and rating statistics.

### Use cases

- Displaying the recommended reading order for a book franchise in a catalog or reading tracker.
- Analyzing rating and review volume trends across installments in a series.
- Distinguishing core main-line novels from companion novellas and short story prequels using position labels.
- Extracting individual book IDs across a series to look up full metadata using the book endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/series" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"series": "66175"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `series` | string | Yes | A Goodreads series id (`66175`, `66175-middle-earth`) or series URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "books": [
    {
      "author": {
        "author_id": 656983,
        "name": "J.R.R. Tolkien",
        "url": "https://www.goodreads.com/author/show/656983.J_R_R_Tolkien"
      },
      "average_rating": 4.05,
      "book_id": 7332,
      "description": "The Silmarillion is an account of the Elder Days, of the First Age of Tolkien’s world. It is the ancient drama to which the characters in The Lord of the Rin...",
      "editions_count": 652,
      "image_url": "https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1610045590i/7332._SX120_.jpg",
      "pages": 386,
      "position": "0.5",
      "published_year": 1977,
      "ratings_count": 355283,
      "text_reviews_count": 17890,
      "title": "The Silmarillion",
      "url": "https://www.goodreads.com/book/show/7332.The_Silmarillion",
      "work_id": 4733799
    }
  ],
  "description": "See also:\n* Unfinished Tales\n* The History of Middle-Earth\n\nThe Lord of the Rings is an epic high fantasy trilogy written by English philologist and Universi...",
  "observed_at_ms": 1798333229436,
  "primary_works_count": 4,
  "series_id": 66175,
  "title": "Middle Earth Series",
  "total_works_count": 17,
  "url": "https://www.goodreads.com/series/66175"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `series_id` | Unique Goodreads identifier for the series. |
| `title` | Name of the series. |
| `primary_works_count` | Number of core or primary entries in the series. |
| `total_works_count` | Total count of all works in the series, including novellas, companions, and omnibuses. |
| `books[].position` | Order label for the work in the series sequence, returned as a string to support decimals (such as '0.5') or ranges (such as '1-3'). |
| `books[].book_id` | Unique Goodreads identifier for the specific book edition. |
| `books[].average_rating` | Average user rating on a 5-point scale. |
| `books[].ratings_count` | Total count of user ratings submitted for the book. |
| `books[].published_year` | Four-digit year the book was originally published. |
| `books[].author.name` | Full display name of the primary author. |

### Notes

- The `series` parameter accepts a raw numeric ID (`66175`), a slugged ID (`66175-middle-earth`), or a full Goodreads series URL.
- Position values in `books[].position` are strings because series frequently assign fractional positions to prequels (e.g., '0.5') or side stories (e.g., '1.5').
- Individual book IDs (`books[].book_id`) can be passed to [goodreads/book](/apis/goodreads/book) to retrieve full edition metadata, genres, and community reviews.
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/series.json`](../../../catalog/models/goodreads/series.json) · Store page: https://www.sandbase.ai/model/goodreads/series
