# Goodreads Book Reviews API: pricing, parameters and code examples

`goodreads/book-reviews` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fbook-reviews#inspect)

**Price:** about $0.01 per call · **Modes:** sync

What readers say about a book beyond the average rating.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fbook-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fbook-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/book-reviews", "book": "5907"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/book-reviews', {'book': '5907'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/book-reviews", {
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
	result, err := c.Run(ctx, "goodreads/book-reviews", sandbase.Params{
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

Same call via the path form: `POST /v1/api/goodreads/book-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `book` | string | yes | A Goodreads book id (`5907`, `5907.The_Hobbit`), a book URL (`https://www.goodreads.com/book/show/5907.The_Hobbit`, `/book/isbn/<isbn>`) or an ISBN-10/ISBN-13 (Goodreads resolves an ISBN to that edition's page).  |
| `sort` | string |  | default (Goodreads' community order, as on the book page), newest or oldest.  |
| `limit` | number |  | Reviews per page, default 30.  |
| `cursor` | string |  | `next_cursor` from the previous page (only valid with the same book, sort and filters).  |
| `rating` | number |  | Only reviews with this many stars.  |
| `search` | string |  | Only reviews whose text contains these words.  |
| `language` | string |  | Only reviews in this language (ISO 639-1 code such as en, es, de).  |

## Details

This API retrieves community reviews for all editions of a Goodreads book work. It accepts a book identifier—such as an ID, URL, or ISBN—along with optional filters for star rating, text search, language, sorting, and pagination. Each response includes the review text, engagement metrics, spoiler indicators, and reviewer profile details.

### Use cases

- Analyze reader sentiment and recurring feedback themes for a specific title.
- Filter for low-star reviews to surface specific critiques and content warnings.
- Extract top-rated community reviews to display on external bookstore or library catalog pages.
- Identify influential book reviewers based on follower counts and engagement metrics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/book-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"book": "5907"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `book` | string | Yes | A Goodreads book id (`5907`, `5907.The_Hobbit`), a book URL (`https://www.goodreads.com/book/show/5907.The_Hobbit`, `/book/isbn/<isbn>`) or an ISBN-10/ISBN-13 (Goodreads resolves an ISBN to that edition's page). |
| `cursor` | string | No | `next_cursor` from the previous page (only valid with the same book, sort and filters). |
| `language` | string | No | Only reviews in this language (ISO 639-1 code such as en, es, de). |
| `limit` | number | No | Reviews per page, default 30. |
| `rating` | number | No | Only reviews with this many stars. |
| `search` | string | No | Only reviews whose text contains these words. |
| `sort` | string | No | default (Goodreads' community order, as on the book page), newest or oldest. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "book_id": 5907,
  "language": null,
  "next_cursor": "5907.default.all.all.811c9dc5~MTU2MDEsMTY4Nzk4ODA3Mjc3Mw",
  "observed_at_ms": 1798333216624,
  "rating": null,
  "reviews": [
    {
      "comment_count": 155,
      "created_at": "2008-11-05T15:18:37Z",
      "like_count": 940,
      "rating": 5,
      "review_id": "36953286",
      "reviewer": {
        "followers_count": 121567,
        "image_url": "https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/users/1291462190i/1526851._UX200_CR0,50,200,200_.jpg",
        "is_author": false,
        "name": "Will Byrnes",
        "reviews_count": 1373,
        "url": "https://www.goodreads.com/user/show/1526851-will-byrnes",
        "user_id": 1526851
      },
      "shelf": "read",
      "spoiler": false,
      "tags": [
        "all-time-favorites-fiction"
      ],
      "text": "In a hole in the ground there lived a hobbit.\nBooks exist in time and place and our experience of them is affected by the specific time and place in which we...",
      "updated_at": "2026-10-23T05:36:45Z",
      "url": "https://www.goodreads.com/review/show/36953286"
    }
  ],
  "search": null,
  "sort": "default",
  "title": "The Hobbit, or There and Back Again",
  "total_count": 96951,
  "url": "https://www.goodreads.com/book/show/5907.The_Hobbit_or_There_and_Back_Again",
  "work_id": 1540236
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_count` | The total number of community reviews matching the specified filters across all editions of the book. |
| `next_cursor` | Opaque pagination token to pass as cursor in the next request to fetch the subsequent page of reviews. |
| `reviews[].review_id` | Unique Goodreads identifier for the individual review as a string. |
| `reviews[].rating` | Star rating assigned by the reviewer, on a scale from 1 to 5. |
| `reviews[].text` | The full text content of the book review. |
| `reviews[].spoiler` | Boolean flag indicating whether the review has been marked as containing plot spoilers. |
| `reviews[].like_count` | Total number of likes the review has received from community members. |
| `reviews[].created_at` | Timestamp when the review was originally published, formatted in ISO 8601 UTC. |
| `reviews[].reviewer.name` | Display name of the user who authored the review. |
| `reviews[].reviewer.followers_count` | Total number of Goodreads followers the reviewer currently has. |

### Notes

- Accepts a Goodreads numeric ID, slugged ID (`5907.The_Hobbit`), full book URL, or an ISBN-10/ISBN-13 in the `book` field.
- To paginate, pass the returned `next_cursor` into `cursor` while keeping the original `book`, `sort`, and filter values unchanged.
- Sort order defaults to Goodreads community ranking via `default`, but can also be set to `newest` or `oldest`.
- Use [goodreads/book](/apis/goodreads/book) to retrieve core metadata, genres, and aggregate ratings for the target title.
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/book-reviews.json`](../../../catalog/models/goodreads/book-reviews.json) · Store page: https://www.sandbase.ai/model/goodreads/book-reviews
