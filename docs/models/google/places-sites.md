# Google Places Sites Search API: pricing, parameters and code examples

`google/places-sites` · data API · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fplaces-sites#inspect)

**Price:** $0.01 per call · **Modes:** sync

Retrieve directories, guides, and place comparison results from the Google Places sites tab for a target search query.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fplaces-sites#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fplaces-sites#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/places-sites", "q": "restaurants"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google/places-sites', {'q': 'restaurants'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google/places-sites", {
  "q": "restaurants"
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
	result, err := c.Run(ctx, "google/places-sites", sandbase.Params{
		"q": "restaurants",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google/places-sites` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query you want to search on Google's Places sites tab (e.g., restaurants in Lyon).  |
| `gl` | string |  | Parameter defines the country to use for the Google Places Sites search. It's a two-letter country code. (e.g., fr for France, de for Germany, or ie for Ireland). It defaults to fr. Google shows the Places sites tab…  |
| `hl` | string |  | Parameter defines the language to use for the Google Places Sites search. It's a two or three-letter language code. (e.g., en for English, es for Spanish, or fr for French), optionally followed by a two-letter or…  |
| `lr` | string |  | Parameter defines one or multiple languages to limit the search to. It uses lang_{two-letter language code} to specify languages and \ \| as a delimiter. (e.g., lang_fr\ \| lang_de will only search French and German…  |
| `tbs` | string |  | (to be searched) parameter defines advanced search parameters that aren't possible in the regular query field. (e.g., qdr:m for the results of the past month).  |
| `uds` | string |  | Parameter enables to filter search. It's a string provided by Google as a filter. uds values are provided under the section: filters with uds, q and serpapi_link values provided for each filter.  |
| `nfpr` | string |  | Parameter defines the exclusion of results from an auto-corrected query when the original query is spelled wrong. It can be set to 1 to exclude these results, or 0 to include them (default). Note that this parameter…  |
| `safe` | string |  | Parameter defines the level of filtering for adult content. It can be set to active or off, by default Google will blur explicit content.  |
| `uule` | string |  | Parameter is the Google encoded location you want to use for the search. **uule and location parameters can't be used together.** **For consistent results with coordinates-based uule parameter, a matching gl parameter…  |
| `start` | string |  | Parameter defines the result offset. It skips the given number of results. It's used for pagination. (e.g., 0 (default) is the first page of results, 10 is the 2nd page of results, 20 is the 3rd page of results, etc.).  |
| `filter` | string |  | Parameter defines if the filters for 'Similar Results' and 'Omitted Results' are on or off. It can be set to 1 (default) to enable these filters, or 0 to disable these filters.  |
| `location` | string |  | Parameter defines from where you want the search to originate. If several locations match the location requested, we'll pick the most popular one. Head to the [/locations.json API](https://serpapi.com/locations-api) if…  |
| `google_domain` | string |  | Parameter defines the Google domain to use. It defaults to google.com. Head to the [Google domains page](https://serpapi.com/google-domains) for a full list of supported Google domains.  |

## Details

This endpoint extracts search results from the Google Places sites tab, displaying local directories, booking platforms, and guide sites. It requires a search query and accepts regional parameters such as country code, language, and geographic coordinates. The response includes organic result links, snippets, category filters, and related search queries.

### Use cases

- Extract directory and review site rankings for local business categories.
- Identify prominent booking and aggregator platforms across specific European regions.
- Monitor domain visibility across regional guide and place comparison listings.
- Collect query suggestions and category filters for regional market analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google/places-sites" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"gl": "fr", "q": "restaurants"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query you want to search on Google's Places sites tab (e.g., restaurants in Lyon). |
| `location` | string | No | Parameter defines from where you want the search to originate. If several locations match the location requested, we'll pick the most popular one. Head to the [/locations.json API](https://serpapi.com/locations-api) if you need more precise control. The location and uule parameters can't be used together. It is recommended to specify location at the city level in order to simulate a real user’s search. If location is omitted, the search may take on the location of the proxy. The location must be in a country where Google shows the Places sites tab (see gl). |
| `uule` | string | No | Parameter is the Google encoded location you want to use for the search. **uule and location parameters can't be used together.** **For consistent results with coordinates-based uule parameter, a matching gl parameter is required.** **Head to [UULE Generator](https://serpapi.com/tools/uule-generator) if you need to convert a location or GPS coordinates to uule parameter, and vice versa.** |
| `google_domain` | string | No | Parameter defines the Google domain to use. It defaults to google.com. Head to the [Google domains page](https://serpapi.com/google-domains) for a full list of supported Google domains. |
| `gl` | string | No | Parameter defines the country to use for the Google Places Sites search. It's a two-letter country code. (e.g., fr for France, de for Germany, or ie for Ireland). It defaults to fr. Google shows the Places sites tab only in the European Economic Area, Turkey, and some overseas territories. Head to the [Google Places Sites countries page](https://serpapi.com/google-places-sites-countries) for a full list of supported countries. **When location is set, it defaults to the country of the location, if Google shows the Places sites tab in that country.** **The country is chosen by this parameter alone, not by google_domain or uule.** |
| `hl` | string | No | Parameter defines the language to use for the Google Places Sites search. It's a two or three-letter language code. (e.g., en for English, es for Spanish, or fr for French), optionally followed by a two-letter or three-digit region code (e.g., en-gb for British English, or es-419 for Latin American Spanish). Head to the [Google languages page](https://serpapi.com/google-languages) for a full list of supported Google languages. When it is omitted, Google chooses the language, usually the main language of the country set by gl. |
| `lr` | string | No | Parameter defines one or multiple languages to limit the search to. It uses lang_{two-letter language code} to specify languages and \ / as a delimiter. (e.g., lang_fr\ / lang_de will only search French and German pages). Head to the [Google lr languages page](https://serpapi.com/google-lr-languages) for a full list of supported languages. |
| `tbs` | string | No | (to be searched) parameter defines advanced search parameters that aren't possible in the regular query field. (e.g., qdr:m for the results of the past month). |
| `safe` | string | No | Parameter defines the level of filtering for adult content. It can be set to active or off, by default Google will blur explicit content. |
| `nfpr` | string | No | Parameter defines the exclusion of results from an auto-corrected query when the original query is spelled wrong. It can be set to 1 to exclude these results, or 0 to include them (default). Note that this parameter may not prevent Google from returning results for an auto-corrected query if no other results are available. |
| `filter` | string | No | Parameter defines if the filters for 'Similar Results' and 'Omitted Results' are on or off. It can be set to 1 (default) to enable these filters, or 0 to disable these filters. |
| `uds` | string | No | Parameter enables to filter search. It's a string provided by Google as a filter. uds values are provided under the section: filters with uds, q and serpapi_link values provided for each filter. |
| `start` | string | No | Parameter defines the result offset. It skips the given number of results. It's used for pagination. (e.g., 0 (default) is the first page of results, 10 is the 2nd page of results, 20 is the 3rd page of results, etc.). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filters": [
    {
      "link": "https://www.google.com/search?sca_esv=45582cf7a81fb0ed&gl=fr&sxsrf=AKL5yDgr9u4_cX2QsPx64epktPSF69-3mQ:1798396418305&q=Restaurants+%C3%A0+proximit%C3%A9+de+mo...",
      "name": "À proximité de moi",
      "parameters": {
        "q": "Restaurants à proximité de moi",
        "uds": "AE2AFgbf06ZzDvczg9XBG5Z3qflX_cqxV9uxgXw1c6x1T0USKRhzVuwAZaA9s89o2_TvlV4Ht7bf0AGXNEr22bF20AhqNQm3f6HvApx6vwqehmTKmZwgJJS8EVN_wnyAPGX7ljR1vPcxw_oVQ-grnqh49m8hm..."
      },
      "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=google_places_sites&gl=fr&google_domain=google.com&q=Restaurants+%C3%A0+proximit%C3%A9+de+moi&uds=AE2AF..."
    }
  ],
  "organic_results": [
    {
      "about_page_link": "https://www.google.com/search/about-this-result?origin=www.google.com&req=ChdodHRwczovL3d3dy50aGVmb3JrLmZyLxIEGgIIABqgAxICCAEaAggBIgAqADIGCAESAmZyOgBCBAgBEAR...",
      "about_page_serpapi_link": "https://serpapi.com/search.json?engine=google_about_this_result&google_domain=google.com&req_token=ChdodHRwczovL3d3dy50aGVmb3JrLmZyLxIEGgIIABqgAxICCAEaAggBIg...",
      "about_this_result": {
        "languages": [
          "fr"
        ],
        "regions": [
          "FR"
        ],
        "source": {
          "description": "Avec TheFork : choisissez et réservez gratuitement dans les meilleurs restaurants de votre ville. Profitez aussi des promotions sur une sélection de ...",
          "icon": "https://serpapi.com/images/i/iVBORw0KGgoAAAANSUhEUgAAABwAAAAcCAMAAABF0y-mAAAAeFBMVEWC_26D_26F_2-G_2-H_2-A_W5dymY_oGElgF0MbVsfelw3lmBWwGV79W2E_25FqGIAVlkAWlkA...",
          "source_info_link": "https://www.thefork.fr/"
        }
      },
      "displayed_link": "https://www.thefork.fr",
      "favicon": "https://serpapi.com/images/i/iVBORw0KGgoAAAANSUhEUgAAABwAAAAcCAMAAABF0y-mAAAAeFBMVEWC_26D_26F_2-G_2-H_2-A_W5dymY_oGElgF0MbVsfelw3lmBWwGV79W2E_25FqGIAVlkAWlkA...",
      "link": "https://www.thefork.fr/",
      "position": 1,
      "redirect_link": "https://www.google.com/url?opi=89978449&q=https://www.thefork.fr/&sa=U&ved=2ahUKEwilp7bdnPSYAxXgMjQIHQEhJ2EQFnoECCIQAQ&usg=AOvVaw1jOeXn5yh93hOlqCh1cAkd",
      "snippet": "Avec TheFork : choisissez et réservez gratuitement dans les meilleurs restaurants de votre ville. Profitez aussi des promotions sur une sélection de ...",
      "snippet_highlighted_words": [
        "choisissez et réservez gratuitement dans les meilleurs restaurants de votre ville"
      ],
      "source": "thefork.fr",
      "thumbnail": "https://serpapi.com/searches/6b315a013107b8e5c28847b3/images/uEel2CJ5ineRheDPEEyGsp8Wb5dUSSfkQyT5ia6yJ7Q.jpg",
      "title": "TheFork - Réservez dans les meilleurs restaurants de ..."
    }
  ],
  "pagination": {
    "current": 1,
    "next": "https://www.google.com/search?q=restaurants&sca_esv=45582cf7a81fb0ed&udm=local_cs&gl=fr&sxsrf=AKL5yDgr9u4_cX2QsPx64epktPSF69-3mQ:1798396418305&ei=Aloxa6WeEuD..."
  },
  "related_searches": [
    {
      "block_position": 1,
      "link": "https://www.google.com/search?sca_esv=45582cf7a81fb0ed&udm=local_cs&gl=fr&sxsrf=AKL5yDgr9u4_cX2QsPx64epktPSF69-3mQ:1798396418305&q=Restaurants+%C3%A0+proximi...",
      "query": "Restaurants à proximité de moi",
      "serpapi_link": "https://serpapi.com/search.json?device=desktop&engine=google_places_sites&gl=fr&google_domain=google.com&q=Restaurants+%C3%A0+proximit%C3%A9+de+moi"
    }
  ],
  "search_information": {
    "organic_results_state": "Results for exact spelling",
    "query_displayed": "restaurants",
    "time_taken_displayed": 0.28,
    "total_results": 244000000
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:33:37 UTC",
    "google_places_sites_url": "https://www.google.com/search?q=restaurants&gl=fr&udm=local_cs",
    "id": "6b315a013107b8e5c28847b3",
    "json_endpoint": "https://serpapi.com/searches/P5y2YngpDEUnIbxGChYq7AbxE1YvvdI1-uI1TUhK4KE/6b315a013107b8e5c28847b3.json",
    "markdown_endpoint": "https://serpapi.com/searches/P5y2YngpDEUnIbxGChYq7AbxE1YvvdI1-uI1TUhK4KE/6b315a013107b8e5c28847b3.md",
    "processed_at": "2026-12-27 18:33:37 UTC",
    "raw_html_file": "https://serpapi.com/searches/P5y2YngpDEUnIbxGChYq7AbxE1YvvdI1-uI1TUhK4KE/6b315a013107b8e5c28847b3.html",
    "status": "Success",
    "total_time_taken": 0.8
  },
  "search_parameters": {
    "device": "desktop",
    "engine": "google_places_sites",
    "gl": "fr",
    "google_domain": "google.com",
    "q": "restaurants"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?device=desktop&engine=google_places_sites&gl=fr&google_domain=google.com&q=restaurants&start=10",
    "next_link": "https://serpapi.com/search.json?device=desktop&engine=google_places_sites&gl=fr&google_domain=google.com&q=restaurants&start=10"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].title` | The title of the search result listing. |
| `organic_results[].link` | The destination URL of the directory or guide page. |
| `organic_results[].snippet` | A summary snippet describing the content of the target website. |
| `organic_results[].position` | The display order rank of the result on the page. |
| `organic_results[].source` | The name of the publishing domain or organization. |
| `filters[].name` | The label text of an available category or location filter. |
| `pagination.next` | The link to fetch the subsequent page of search results. |
| `related_searches[].query` | The search term for an associated query recommendation. |

### Notes

- The Places sites tab is restricted to supported regions, primarily within the European Economic Area, Turkey, and select territories.
- The location and uule parameters are mutually exclusive and cannot be supplied together.
- Pagination is handled via the link provided in the pagination.next field when additional pages exist.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google/places-sites.json`](../../../catalog/models/google/places-sites.json) · Store page: https://www.sandbase.ai/model/google/places-sites
