# ResearchGate Literature Search API: pricing, parameters and code examples

`researchgate/publications` · data API · ResearchGate · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/researchgate.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=researchgate%2Fpublications#inspect)

**Price:** $0.01 per call · **Modes:** sync

Search for research papers, books, and articles on ResearchGate using text queries and boolean operators. Returns titles, author details, dates, and identifiers such as DOI, ISBN, and ISSN.

## Pricing

- **$0.01 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=researchgate%2Fpublications#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=researchgate%2Fpublications#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "researchgate/publications", "q": "Coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('researchgate/publications', {'q': 'Coffee'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("researchgate/publications", {
  "q": "Coffee"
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
	result, err := c.Run(ctx, "researchgate/publications", sandbase.Params{
		"q": "Coffee",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/researchgate/publications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Parameter defines the query to search for publications on ResearchGate. You can use AND, OR, NOT, quotation marks, and parentheses, as in ResearchGate's search.  |
| `page` | string |  | Parameter defines the page number. It's used for pagination. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Maximum page value is 100, the last page ResearchGate serves.  |

## Details

This endpoint retrieves academic papers and research documents listed on ResearchGate based on search keywords. It accepts query strings supporting boolean operators, quotes, and grouping parentheses alongside an optional page parameter. Returned items include metadata such as titles, authors, external profile links, dates, and catalog identifiers.

### Use cases

- Track scientific literature and conference proceedings across specific scientific fields.
- Extract author contributor profiles and institutional affiliations for academic talent mapping.
- Retrieve digital object identifiers (DOIs) and ISSNs to verify citation catalogs.
- Monitor recent academic articles associated with targeted research topics or keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/researchgate/publications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "Coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Parameter defines the query to search for publications on ResearchGate. You can use AND, OR, NOT, quotation marks, and parentheses, as in ResearchGate's search. |
| `page` | string | No | Parameter defines the page number. It's used for pagination. (e.g., 1 (default) is the first page of results, 2 is the 2nd page of results, etc.). Maximum page value is 100, the last page ResearchGate serves. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "organic_results": [
    {
      "authors": [
        {
          "link": "https://www.researchgate.net/profile/Kevin-Coffee",
          "name": "Kevin Coffee",
          "thumbnail": "https://i1.rgstatic.net/ii/profile.image/11431281754412309-1764591967993_Q64/Kevin-Coffee.jpg"
        }
      ],
      "available_from": "https://www.researchgate.net/profile/Kevin-Coffee",
      "date": "Jan 2026",
      "doi": "10.4324/9781003491354",
      "isbn": "9781003491354",
      "link": "https://www.researchgate.net/publication/393044526_The_End_of_the_Museum_Culture_Colonialism_and_Liberation_Intro",
      "position": 1,
      "result_id": "393044526",
      "thumbnail": "https://i1.rgstatic.net/publication/393044526_The_End_of_the_Museum_Culture_Colonialism_and_Liberation_Intro/links/6862bbb292697d42903befe4/smallpreview.png",
      "title": "The End of the Museum: Culture, Colonialism and Liberation (Intro)",
      "type": "Book"
    }
  ],
  "search_information": {
    "query_displayed": "Coffee",
    "total_results": 126012
  },
  "search_metadata": {
    "created_at": "2026-12-27 18:34:29 UTC",
    "id": "6b315a35c0714e4a46e5e129",
    "json_endpoint": "https://serpapi.com/searches/AVhVX41t483Qo1CZwaVFm5Vw6P8m489dFMIkvIyvG0M/6b315a35c0714e4a46e5e129.json",
    "markdown_endpoint": "https://serpapi.com/searches/AVhVX41t483Qo1CZwaVFm5Vw6P8m489dFMIkvIyvG0M/6b315a35c0714e4a46e5e129.md",
    "processed_at": "2026-12-27 18:34:29 UTC",
    "raw_html_file": "https://serpapi.com/searches/AVhVX41t483Qo1CZwaVFm5Vw6P8m489dFMIkvIyvG0M/6b315a35c0714e4a46e5e129.html",
    "researchgate_publications_url": "https://www.researchgate.net/search/publication?q=Coffee",
    "status": "Success",
    "total_time_taken": 4.5
  },
  "search_parameters": {
    "engine": "researchgate_publications",
    "q": "Coffee"
  },
  "serpapi_pagination": {
    "current": 1,
    "next": "https://serpapi.com/search.json?engine=researchgate_publications&page=2&q=Coffee",
    "other_pages": {
      "10": "https://serpapi.com/search.json?engine=researchgate_publications&page=10&q=Coffee",
      "2": "https://serpapi.com/search.json?engine=researchgate_publications&page=2&q=Coffee",
      "3": "https://serpapi.com/search.json?engine=researchgate_publications&page=3&q=Coffee",
      "4": "https://serpapi.com/search.json?engine=researchgate_publications&page=4&q=Coffee",
      "5": "https://serpapi.com/search.json?engine=researchgate_publications&page=5&q=Coffee"
    }
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `organic_results[].title` | The title of the research work or document. |
| `organic_results[].type` | The classification of the record, such as Book or Article. |
| `organic_results[].date` | The release month and year associated with the document. |
| `organic_results[].doi` | The Digital Object Identifier assigned to the work. |
| `organic_results[].authors[].name` | The full name of a contributing author. |
| `organic_results[].authors[].link` | The URL to the contributor profile or scientific contribution page. |
| `organic_results[].link` | The direct URL to the document entry on ResearchGate. |
| `search_information.total_results` | The total number of records matching the search query. |

### Notes

- The q parameter accepts search terms along with boolean operators including AND, OR, NOT, quotation marks, and parentheses.
- Pagination is controlled using the page parameter, which accepts page numbers up to a maximum limit of 100.
- Identifiers such as doi, isbn, and issn appear conditionally depending on the document type.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/researchgate/publications.json`](../../../catalog/models/researchgate/publications.json) · Store page: https://www.sandbase.ai/model/researchgate/publications
