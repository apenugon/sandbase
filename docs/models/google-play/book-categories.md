# Google Play Book Categories API: pricing, parameters and code examples

`google-play/book-categories` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fbook-categories#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List book categories and subcategories on Google Play for a specified country and language.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fbook-categories#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fbook-categories#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/book-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/book-categories', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/book-categories", {});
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
	result, err := c.Run(ctx, "google-play/book-categories", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/book-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `country` | string |  | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's…  |
| `language` | string |  | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language.  |

## Details

This endpoint returns book classifications on Google Play across formats such as ebooks, audiobooks, comics, and children's books. It outputs both top-level groups and subcategories alongside their hierarchy and IDs. Optional parameters configure the storefront country, display language, and maximum record count.

### Use cases

- Map Google Play category identifiers for use in downstream book queries.
- Audit regional taxonomy differences across various national storefronts.
- Localize book category navigation structures into different target languages.
- Track category ranking orders and format divisions across the store.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/book-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Selects the Google Play storefront country or region using a lowercase code such as us. The default is us. For search and profile it changes the storefront being queried, not the user's phone region or the developer's nationality. For reviews it does not change which reviews come back: reviews vary only with language, so us and gb return the same reviews for the same language. To compare reviews across markets, change language, not only country. Any two-letter ISO 3166-1 country code is accepted. |
| `language` | string | No | Selects the language used for Play Store content and review queries, such as en or zh. The default is en. It does not change country automatically or guarantee that every returned review was written in that language. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "book_categories",
  "count": 68,
  "platform": "google_play",
  "results": [
    {
      "collected_at": "2026-12-27T14:51:52+00:00",
      "format": "ebook",
      "id": "ebooks",
      "level": 1,
      "name": "Ebooks",
      "platform": "google_play",
      "rank": 1,
      "url": "https://play.google.com/store/books"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category records returned in the response. |
| `results[].id` | The unique identifier for the category. |
| `results[].name` | The localized display title of the category. |
| `results[].format` | The media format associated with the category, such as ebook. |
| `results[].level` | The hierarchical tier of the category, where 1 indicates a top-level group and 2 indicates a subcategory. |
| `results[].parent_id` | The identifier of the parent category, present for level 2 subcategories. |
| `results[].parent_name` | The name of the parent category, present for level 2 subcategories. |
| `results[].rank` | The display order position of the category on the storefront. |
| `results[].url` | The web link to the category page on the Google Play Store. |

### Notes

- The country parameter accepts two-letter ISO 3166-1 alpha-2 codes and defaults to us.
- The language parameter determines the text localization for category titles and defaults to en.
- This endpoint does not use pagination and returns all available categories in one call unless truncated by the limit parameter.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/book-categories.json`](../../../catalog/models/google-play/book-categories.json) · Store page: https://www.sandbase.ai/model/google-play/book-categories
