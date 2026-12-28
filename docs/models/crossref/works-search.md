# Crossref Works Search API: pricing, parameters and code examples

`crossref/works-search` · data API · Crossref · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/crossref.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=crossref%2Fworks-search#inspect)

**Price:** about $0.002 per call · **Modes:** sync

Search ~180M Crossref DOIs by bibliographic query, title, or author with filters for work type, publication year range, funding organization, journal ISSN, open CC0/CC BY licenses, and retraction or correction notices.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Fworks-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=crossref%2Fworks-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crossref/works-search", "query": "CRISPR gene editing", "rows": 5}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('crossref/works-search', {'query': 'CRISPR gene editing', 'rows': 5})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("crossref/works-search", {
  "query": "CRISPR gene editing",
  "rows": 5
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
	result, err := c.Run(ctx, "crossref/works-search", sandbase.Params{
		"query": "CRISPR gene editing",
		"rows": 5,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/crossref/works-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `issn` | string |  | Filter by journal ISSN formatted as NNNN-NNNX (for example 0028-0836 for Nature).  |
| `rows` | number |  | Results per page, 1 to 50 (default 10).  |
| `sort` | string |  | Sort field: relevance, published, issued, deposited, indexed, is-referenced-by-count, or references-count.  |
| `type` | string |  | Filter by Crossref work type, for example journal-article, posted-content, proceedings-article, book-chapter, or dataset.  |
| `order` | string |  | Sort direction: desc (default) or asc.  |
| `query` | string |  | Bibliographic query matching title, author, year, and journal (sent as query.bibliographic).  |
| `title` | string |  | Title-focused query (sent as query.title).  |
| `author` | string |  | Author name query (sent as query.author).  |
| `cursor` | string |  | Cursor for deep paging: pass "*" for the first page, then next_cursor from the previous response. Cannot be combined with offset.  |
| `funder` | string |  | Filter by Crossref Funder Registry ID or DOI (for example 100000002 or 10.13039/100000002). Use funders/search to find IDs.  |
| `offset` | number |  | Zero-based result offset (0 to 10,000). Cannot be combined with cursor.  |
| `from_year` | number |  | Include works published on or after this four-digit year (filter=from-pub-date:YYYY).  |
| `until_year` | number |  | Include works published on or before this four-digit year (filter=until-pub-date:YYYY).  |
| `open_license` | boolean |  | When true, restrict results to works carrying canonical CC BY 4.0 or CC0 1.0 license URLs (excludes CC BY 1.0-3.0 from the upstream filter).  |

## Details

This API searches Crossref bibliographic records and returns matching metadata including DOIs, titles, container titles, publishers, citation counts, and licensing flags. Queries can be filtered by parameters such as author, title, work type, publication year, funder ID, ISSN, and open license status. Reference lists are excluded from search results, and closed-license abstracts are automatically removed.

### Use cases

- Locate DOI identifiers and publication metadata for research papers using free-text bibliographic queries.
- Filter academic publications by specific work types, publication years, and open-access licensing.
- Find journal articles associated with specific ISSNs or research funding organizations.
- Track citation metrics and retraction statuses for works indexed across Crossref.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/crossref/works-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "CRISPR gene editing", "rows": 5}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | No | Bibliographic query matching title, author, year, and journal (sent as query.bibliographic). |
| `title` | string | No | Title-focused query (sent as query.title). |
| `author` | string | No | Author name query (sent as query.author). |
| `type` | string | No | Filter by Crossref work type, for example journal-article, posted-content, proceedings-article, book-chapter, or dataset. |
| `from_year` | number | No | Include works published on or after this four-digit year (filter=from-pub-date:YYYY). |
| `until_year` | number | No | Include works published on or before this four-digit year (filter=until-pub-date:YYYY). |
| `funder` | string | No | Filter by Crossref Funder Registry ID or DOI (for example 100000002 or 10.13039/100000002). Use funders/search to find IDs. |
| `issn` | string | No | Filter by journal ISSN formatted as NNNN-NNNX (for example 0028-0836 for Nature). |
| `open_license` | boolean | No | When true, restrict results to works carrying canonical CC BY 4.0 or CC0 1.0 license URLs (excludes CC BY 1.0-3.0 from the upstream filter). |
| `sort` | string | No | Sort field: relevance, published, issued, deposited, indexed, is-referenced-by-count, or references-count. |
| `order` | string | No | Sort direction: desc (default) or asc. |
| `rows` | number | No | Results per page, 1 to 50 (default 10). |
| `offset` | number | No | Zero-based result offset (0 to 10,000). Cannot be combined with cursor. |
| `cursor` | string | No | Cursor for deep paging: pass "*" for the first page, then next_cursor from the previous response. Cannot be combined with offset. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Bibliographic metadata from Crossref (https://api.crossref.org; factual bibliographic metadata is copyright-free / CC0). Abstracts are included only when the...",
  "items": [
    {
      "abstract_license": null,
      "abstract_stripped": false,
      "authors": [],
      "container_title": "AccessScience",
      "created_date": "2017-02-27",
      "deposited_date": "2023-04-25",
      "doi": "10.1036/1097-8542.168060",
      "funders": [],
      "is_open_license": false,
      "is_referenced_by_count": 0,
      "is_retracted": false,
      "issn": [],
      "licenses": [],
      "published_date": null,
      "published_year": null,
      "publisher": "McGraw-Hill Professional",
      "references_count": 0,
      "title": "CRISPR/Cas9 gene editing",
      "type": "dataset",
      "update_to": [],
      "updated_by": [],
      "url": "https://doi.org/10.1036/1097-8542.168060"
    }
  ],
  "items_per_page": 5,
  "next_cursor": null,
  "total_results": 1005490
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_results` | The total number of Crossref records matching the query parameters. |
| `items_per_page` | The maximum number of items requested and returned in the current page. |
| `next_cursor` | The pagination token to retrieve the next page of results when cursor-based pagination is enabled, or null otherwise. |
| `items[].doi` | The Digital Object Identifier assigned to the work. |
| `items[].title` | The primary title of the work as a string. |
| `items[].type` | The Crossref content classification of the item, such as dataset, database, or journal-article. |
| `items[].publisher` | The name of the publishing organization that registered the DOI. |
| `items[].is_referenced_by_count` | The count of other Crossref-registered works that cite this item. |
| `items[].is_open_license` | A boolean indicating whether the work has verified CC0 or CC BY open licenses. |
| `items[].is_retracted` | A boolean indicating whether a retraction notice has been issued for this work. |

### Notes

- Pagination supports standard offset paging up to 10,000 results, or cursor paging via `*` and `next_cursor` for deep navigation; these two methods cannot be combined.
- The `rows` parameter accepts values from 1 to 50, defaulting to 10 results per request.
- Full reference lists are excluded from these search results; retrieve full references using a returned DOI via [crossref/works-get](/apis/crossref/works-get).
- Funder filters require Crossref Funder Registry IDs or DOIs, which can be looked up using [crossref/funders-search](/apis/crossref/funders-search).
- Data comes from Crossref and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/crossref/works-search.json`](../../../catalog/models/crossref/works-search.json) · Store page: https://www.sandbase.ai/model/crossref/works-search
