# Goodreads Book API: pricing, parameters and code examples

`goodreads/book` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fbook#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Ratings, genres, series and identifiers for one book.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fbook#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fbook#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/book", "book": "5907"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/book', {'book': '5907'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/book", {
  "book": "5907"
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
	result, err := c.Run(ctx, "goodreads/book", sandbase.Params{
		"book": "5907",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/goodreads/book` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `book` | string | yes | A Goodreads book id (`5907`, `5907.The_Hobbit`), a book URL (`https://www.goodreads.com/book/show/5907.The_Hobbit`, `/book/isbn/<isbn>`) or an ISBN-10/ISBN-13 (Goodreads resolves an ISBN to that edition's page).  |

## Details

This API retrieves metadata, community ratings, and related literary details for a single Goodreads book. It accepts a Goodreads book ID, full book URL, or an ISBN-10/ISBN-13 string to locate the edition.

### Use cases

- Displaying book details such as title, description, cover image, and page count on a book catalog page.
- Retrieving community rating statistics, including average score and star distributions, for review aggregators.
- Mapping books to their series name and entry position for reading-order trackers.
- Collecting literary awards, character lists, and publication history for editorial or research databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"book": "5907"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `book` | string | Yes | A Goodreads book id (`5907`, `5907.The_Hobbit`), a book URL (`https://www.goodreads.com/book/show/5907.The_Hobbit`, `/book/isbn/<isbn>`) or an ISBN-10/ISBN-13 (Goodreads resolves an ISBN to that edition's page). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asin": "B0DN8P5BQF",
  "authors": [
    {
      "author_id": 656983,
      "name": "J.R.R. Tolkien",
      "role": "Author",
      "url": "https://www.goodreads.com/author/show/656983.J_R_R_Tolkien"
    }
  ],
  "awards": [
    {
      "category": null,
      "designation": "WINNER",
      "name": "Keith Barker Millennium Book Award",
      "url": "https://www.goodreads.com/award/show/3054-keith-barker-millennium-book-award",
      "year": 2000
    }
  ],
  "book_id": 5907,
  "characters": [
    {
      "name": "Gandalf",
      "url": "https://www.goodreads.com/characters/17-gandalf"
    }
  ],
  "currently_reading_count": 121404,
  "description": "In a hole in the ground there lived a hobbit. Not a nasty, dirty, wet hole, filled with the ends of worms and an oozy smell, nor yet a dry, bare, sandy hole ...",
  "discussions_count": 848,
  "discussions_url": "https://www.goodreads.com/topic/list_book/5907",
  "format": "Paperback",
  "genres": [
    "Fantasy"
  ],
  "image_url": "https://m.media-amazon.com/images/S/compressed.photo.goodreads.com/books/1546071216i/5907.jpg",
  "isbn": null,
  "isbn13": null,
  "language": "English",
  "observed_at_ms": 1798333216969,
  "pages": 366,
  "places": [],
  "published_date": "2002-08-15",
  "publisher": "Houghton Mifflin",
  "questions_count": 116,
  "questions_url": "https://www.goodreads.com/book/5907/questions",
  "quotes_count": 933,
  "quotes_url": "https://www.goodreads.com/work/quotes/1540236",
  "rating": {
    "average": 4.3,
    "count": 4696233,
    "distribution": [
      {
        "count": 2545684,
        "percent": 54.2,
        "stars": 5
      }
    ],
    "text_reviews_count": 97340
  },
  "review_languages": [
    {
      "count": 81613,
      "language": "en"
    }
  ],
  "series": [
    {
      "position": "1",
      "series_id": 66175,
      "title": "Middle Earth",
      "url": "https://www.goodreads.com/series/66175-middle-earth"
    }
  ],
  "title": "The Hobbit, or There and Back Again",
  "title_complete": "The Hobbit, or There and Back Again",
  "url": "https://www.goodreads.com/book/show/5907.The_Hobbit_or_There_and_Back_Again",
  "want_to_read_count": 1418319,
  "work": {
    "editions_url": "https://www.goodreads.com/work/editions/1540236",
    "first_published_date": "1937-09-21",
    "original_title": "The Hobbit",
    "url": "https://www.goodreads.com/work/1540236-the-hobbit",
    "work_id": 1540236
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `book_id` | The unique numerical identifier for the book edition on Goodreads. |
| `title` | The title of the specific book edition. |
| `authors[].name` | The full name of a contributor or author. |
| `authors[].role` | The role of the contributor, such as Author, Editor, or Illustrator. |
| `rating.average` | The average community rating score on a 5-point scale. |
| `rating.distribution[].stars` | The star tier represented in the rating breakdown, from 1 to 5. |
| `series[].position` | The position or entry number of the book within the series as a string. |
| `work.first_published_date` | The original publication date of the underlying work in YYYY-MM-DD format. |
| `review_languages[].language` | The ISO 639-1 two-letter code for the language of the community reviews. |

### Notes

- Accepts a Goodreads numeric ID (e.g., `5907`), a slugged ID (`5907.The_Hobbit`), a full Goodreads URL, or an ISBN string.
- Identifiers like `isbn` and `isbn13` return `null` if the edition uses an `asin` instead.
- To fetch full user review texts, query [goodreads/book-reviews](/apis/goodreads/book-reviews); to retrieve the complete list of books in a sequence, use [goodreads/series](/apis/goodreads/series).
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/book.json`](../../../catalog/models/goodreads/book.json) · Store page: https://www.sandbase.ai/model/goodreads/book
