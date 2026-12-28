# Goodreads Choice Awards API: pricing, parameters and code examples

`goodreads/choice-awards` · data API · Goodreads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/goodreads.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=goodreads%2Fchoice-awards#inspect)

**Price:** about $0.01 per call · **Modes:** sync

Readers' book-of-the-year picks by genre.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fchoice-awards#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=goodreads%2Fchoice-awards#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/choice-awards", "year": 2024}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('goodreads/choice-awards', {'year': 2024})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("goodreads/choice-awards", {
  "year": 2024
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
	result, err := c.Run(ctx, "goodreads/choice-awards", sandbase.Params{
		"year": 2024,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/goodreads/choice-awards` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number |  | Award year; default last year. Ignored when `category` is given.  |
| `category` | string |  | A category slug from the year listing (`readers-favorite-fiction-books-2024`) or its URL.  |

## Details

This API returns Goodreads Choice Awards categories, winning titles, and nominees. Querying by `year` outputs all categories for that year and their winning books, while querying by `category` slug returns detailed nominees and vote totals.

### Use cases

- Listing annual community-voted book winners across literary genres.
- Retrieving category slugs for a specific year to inspect nominee vote breakdowns.
- Displaying annual book-of-the-year covers and titles on reading portals.
- Collecting historical book award winners to enhance catalog recommendation algorithms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/goodreads/choice-awards" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"year": 2024}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | No | A category slug from the year listing (`readers-favorite-fiction-books-2024`) or its URL. |
| `year` | number | No | Award year; default last year. Ignored when `category` is given. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "category": "readers-favorite-fiction-books-2024",
      "name": "Fiction",
      "url": "https://www.goodreads.com/choiceawards/readers-favorite-fiction-books-2024",
      "winner": {
        "book_id": 198902277,
        "image_url": "https://i.gr-assets.com/images/S/compressed.photo.goodreads.com/books/1759683499l/198902277._SY475_.jpg",
        "title": "The Wedding People",
        "url": "https://www.goodreads.com/book/show/198902277"
      }
    }
  ],
  "observed_at_ms": 1798333219202,
  "url": "https://www.goodreads.com/choiceawards/best-books-2024",
  "year": 2024
}
```

### Response fields

| Field | Meaning |
|---|---|
| `year` | The award year as an integer. |
| `url` | The web URL for the general awards page for that year. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the data was fetched. |
| `categories[]` | List of genre categories included in the specified awards year. |
| `categories[].category` | The unique category slug, which can be passed to the `category` request parameter. |
| `categories[].name` | The display name of the award category. |
| `categories[].winner.book_id` | The unique numeric identifier for the winning book on Goodreads. |
| `categories[].winner.title` | The title of the winning book. |
| `categories[].winner.image_url` | Direct URL to the cover image of the winning book. |

### Notes

- If omitted, the `year` parameter defaults to the previous calendar year.
- The `year` parameter is ignored when a `category` slug is provided.
- Use the returned `winner.book_id` with [goodreads/book](/apis/goodreads/book) to retrieve full metadata and author details for a winning title.
- Data comes from Goodreads and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/goodreads/choice-awards.json`](../../../catalog/models/goodreads/choice-awards.json) · Store page: https://www.sandbase.ai/model/goodreads/choice-awards
