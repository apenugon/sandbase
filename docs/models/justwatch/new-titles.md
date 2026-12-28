# JustWatch New Titles API: pricing, parameters and code examples

`justwatch/new-titles` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/justwatch.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=justwatch%2Fnew-titles#inspect)

**Price:** about $0.01 per call · **Modes:** sync

'What came to Netflix in the US today', 'what arrives on Apple TV next week'.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=justwatch%2Fnew-titles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=justwatch%2Fnew-titles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/new-titles", "date": "2026-10-02"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/new-titles', {'date': '2026-10-02'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("justwatch/new-titles", {
  "date": "2026-10-02"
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
	result, err := c.Run(ctx, "justwatch/new-titles", sandbase.Params{
		"date": "2026-10-02",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/justwatch/new-titles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `date` | string | yes | Catalog date (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `first` | number |  | First.  |
| `cursor` | string |  | `next_cursor` from the previous page. Pattern: ^[A-Za-z0-9+/=_-]{1,64}$.  |
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `language` | string |  | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$.  |
| `page_type` | string |  | NEW: offers created on `date`; UPCOMING: announced releases from `date` on.  |
| `providers` | array |  | Providers.  |
| `price_drops` | boolean |  | true lists price drops instead of new offers.  |
| `object_types` | array |  | Object types.  |

## Details

The JustWatch New Titles API returns newly added or upcoming movies and TV seasons for streaming and cinema providers in a specified country on a given date. Each result includes title metadata, external IDs, and the specific offer details such as provider name, monetization model, and direct watch links. It requires at least a target catalog date, with optional filters for country, language, content type, and providers.

### Use cases

- Track movies and show seasons newly added to specific streaming catalogs today.
- Monitor upcoming announced digital and theatrical release dates for a country.
- Sync daily provider additions with external movie databases using IMDb and TMDb IDs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/new-titles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"date": "2026-10-02"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `cursor` | string | No | `next_cursor` from the previous page. Pattern: ^[A-Za-z0-9+/=_-]{1,64}$. |
| `date` | string | Yes | Catalog date (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `first` | number | No | First. |
| `language` | string | No | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$. |
| `object_types` | array<string> | No | Object types. |
| `page_type` | string | No | NEW: offers created on `date`; UPCOMING: announced releases from `date` on. |
| `price_drops` | boolean | No | true lists price drops instead of new offers. |
| `providers` | array<string> | No | Providers. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "date": "2026-10-02",
  "items": [
    {
      "external_ids": {
        "imdb_id": "tt45368240",
        "tmdb_id": "1765072",
        "wikidata_id": "Q141336617"
      },
      "full_path": "/us/movie/you-can-see-everything",
      "id": "tm2982496",
      "object_id": 2982496,
      "object_type": "MOVIE",
      "offer": {
        "available_from": null,
        "available_to": null,
        "country": "US",
        "currency": "USD",
        "date_created": "2026-10-02",
        "element_count": 0,
        "id": "b2Z8dG0yOTgyNDk2OlVTOmJidDpjaW5lbWE6Y2FudmFz",
        "monetization_type": "CINEMA",
        "presentation_type": "CANVAS",
        "provider": {
          "clear_name": "B&B Theatres",
          "icon_url": "https://images.justwatch.com/icon/316101095/s100/bbtheatres.jpeg",
          "package_id": 2120,
          "short_name": "bbt",
          "slug": "bandb-theatres",
          "technical_name": "bbtheatres"
        },
        "retail_price": null,
        "retail_price_value": null,
        "url": "https://www.bbtheatres.com/showtimes/1000051707-you-can-see-everything"
      },
      "original_release_year": 2026,
      "poster_url": "https://images.justwatch.com/poster/357560466/s332/you-can-see-everything.jpg",
      "show": null,
      "title": "You Can See Everything",
      "url": "https://www.justwatch.com/us/movie/you-can-see-everything"
    }
  ],
  "language": "en",
  "next_cursor": "MjA=",
  "observed_at_ms": 1797167836027,
  "page_type": "NEW",
  "total_count": 600
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[].title` | The localized display title of the movie or TV show season. |
| `items[].object_type` | The type of media returned, such as MOVIE or SHOW_SEASON. |
| `items[].external_ids.imdb_id` | The IMDb identifier for the title, formatted with a leading 'tt'. |
| `items[].offer.monetization_type` | The business model for the offer, such as FLATRATE, BUY, RENT, or CINEMA. |
| `items[].offer.provider.clear_name` | The standard display name of the streaming or cinema provider offering the title. |
| `items[].offer.retail_price_value` | The numeric purchase or rental cost in the local currency specified by offer.currency. |
| `items[].show.title` | The parent television show's title when the item is a TV season, or null for movies. |
| `next_cursor` | An opaque base64 string passed to the cursor parameter to retrieve the next page of results. |
| `total_count` | The total number of offers matching the query criteria across all pages for the date. |

### Notes

- Dates must be supplied in standard ISO YYYY-MM-DD format, and country codes must be two-letter uppercase ISO 3166-1 alpha-2 strings.
- Paginate through results by passing the returned next_cursor string into the cursor request parameter.
- Provider technical IDs and identifiers can be resolved against [justwatch/providers](/apis/justwatch/providers), while full media metadata can be fetched via [justwatch/title-detail](/apis/justwatch/title-detail).
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/new-titles.json`](../../../catalog/models/justwatch/new-titles.json) · Store page: https://www.sandbase.ai/model/justwatch/new-titles
