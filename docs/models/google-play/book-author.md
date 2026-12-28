# Google Play Book Author Profile API: pricing, parameters and code examples

`google-play/book-author` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fbook-author#inspect)

**Price:** $0.009 per run in this example (actual price may vary) · **Modes:** sync

Get profile details, biography, and a catalog of titles for a Google Play Books author using an author ID or profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.009 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.009)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fbook-author#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fbook-author#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/book-author", "author_id": "0h35ll"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/book-author', {'author_id': '0h35ll'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/book-author", {
  "author_id": "0h35ll"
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
	result, err := c.Run(ctx, "google-play/book-author", sandbase.Params{
		"author_id": "0h35ll",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/book-author` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's…  |
| `language` | string |  | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language.  |
| `author_id` | string | yes | A book author ID (the author_id from book_detail, such as 0h35ll) or an author page link.  |

## Details

Look up a Google Play Books author page using an author identifier or store URL. The response includes biographical details, total title counts, and a list of books with ratings, formats, and regional pricing. Optional parameters allow selection of the storefront country and display language.

### Use cases

- Extract an author's complete catalog of ebooks and audiobooks on Google Play.
- Monitor regional pricing and discount changes across an author's titles.
- Track review ratings and primary categories for works by specific authors.
- Aggregate author biographical information and profile images for book databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/book-author" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"author_id": "0h35ll"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `author_id` | string | Yes | A book author ID (the author_id from book_detail, such as 0h35ll) or an author page link. |
| `country` | string | No | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's nationality. For reviews it does not change which reviews come back: reviews vary only with language, so us and gb return the same reviews for the same language. To compare reviews across markets, change language, not only country. Any two-letter ISO 3166-1 country code is accepted. |
| `language` | string | No | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "book_author",
  "platform": "google_play",
  "results": {
    "author_id": "0h35ll",
    "avatar_url": "https://play-lh.googleusercontent.com/t87FkvI4Vo0Su0Fdz0CzzXVo6TqIu9HMm5IbBn1bBMcby63MzSLFVPTPKz_O5tNk",
    "bio": "Jennette McCurdy is the #1 New York Times bestselling author of Half His Age and I'm Glad My Mom Died. Her memoir, I'm Glad My Mom Died, is the winner of the...",
    "book_count": 11,
    "books": [
      {
        "author": "Jennette McCurdy",
        "book_id": "lRhJEAAAQBAJ",
        "category": "Biographies & memoirs",
        "cover_url": "https://play.google.com/books/publisher/content/images/frontcover/lRhJEAAAQBAJ?fife",
        "currency": "USD",
        "description": "* #1 NEW YORK TIMES BESTSELLER * #1 INTERNATIONAL BESTSELLER * MORE THAN 3 MILLION COPIES SOLD!\n \nA heartbreaking and hilarious memoir by iCarly and Sam & Ca...",
        "format": "ebook",
        "is_free": false,
        "price": 14.99,
        "price_label": "$14.99",
        "rating": 4.7150707,
        "title": "I'm Glad My Mom Died",
        "url": "https://play.google.com/store/books/details/Jennette_McCurdy_I_m_Glad_My_Mom_Died?id=lRhJEAAAQBAJ"
      }
    ],
    "collected_at": "2026-12-27T14:51:44+00:00",
    "display_name": "Jennette McCurdy",
    "platform": "google_play",
    "url": "https://play.google.com/store/info/name/Jennette_McCurdy?id=0h35ll"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.author_id` | Unique identifier for the author on Google Play. |
| `results.display_name` | Full name of the author as shown on their profile page. |
| `results.bio` | Biographical summary of the author. |
| `results.book_count` | Total number of titles associated with the author profile. |
| `results.books[].book_id` | Unique identifier for the book. |
| `results.books[].title` | Title of the book. |
| `results.books[].format` | Media type of the title, such as ebook or audiobook. |
| `results.books[].rating` | Average user rating out of 5 stars. |
| `results.books[].price` | Current listing cost in the selected storefront currency. |
| `results.books[].original_price` | Standard price before discounts, included when an item is on sale. |

### Notes

- Accepts either a raw author ID (such as 0h35ll) or a full Google Play author store URL.
- Returns up to 200 titles for the specified author.
- Prices, currencies, and localized charts follow the provided two-letter country code, which defaults to us.

### Pricing

$0.009 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/book-author.json`](../../../catalog/models/google-play/book-author.json) · Store page: https://www.sandbase.ai/model/google-play/book-author
