# Firecrawl Research Search API: pricing, parameters and code examples

`firecrawl/research-search` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Fresearch-search#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Find research papers, studies and preprints about a topic or research question, for a literature review or to cite the evidence, then use indexed paperIds for follow-up calls.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/research-search", "query": "attention mechanism transformer language models"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/research-search', {'query': 'attention mechanism transformer language models'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/research-search", {
  "query": "attention mechanism transformer language models"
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
	result, err := c.Run(ctx, "firecrawl/research-search", sandbase.Params{
		"query": "attention mechanism transformer language models",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/research-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `k` | number |  | Maximum results to return.  |
| `to` | string |  | Inclusive end date, YYYY-MM-DD.  |
| `from` | string |  | Inclusive start date, YYYY-MM-DD.  |
| `sort` | string |  | relevance (default) or date_desc, which returns the newest of the most relevant papers.  |
| `query` | string | yes | Question or search phrase.  |
| `authors` | array |  | Author filters.  |
| `categories` | array |  | Paper categories.  |

## Details

The Firecrawl Research Search API queries academic papers, preprints, and related web documents, returning ranked results with titles, abstracts, author lists, and identifier metadata. It requires a search query string and accepts optional parameters for result count, date filters, author filters, category filters, and sort order.

### Use cases

- Compile relevant studies and preprints for automated literature reviews.
- Look up standard publication identifiers like arXiv IDs, DOIs, and PMIDs for a research topic.
- Filter recent publications within a defined date window to track new developments in a field.
- Retrieve indexed paper identifiers to feed into subsequent document retrieval and analysis pipelines.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/research-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention mechanism transformer language models"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Question or search phrase. |
| `k` | number | No | Maximum results to return. |
| `authors` | array<string> | No | Author filters. |
| `categories` | array<string> | No | Paper categories. |
| `from` | string | No | Inclusive start date, YYYY-MM-DD. |
| `to` | string | No | Inclusive end date, YYYY-MM-DD. |
| `sort` | string | No | relevance (default) or date_desc, which returns the newest of the most relevant papers. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "partial": false,
  "results": [
    {
      "abstract": "The Transformer is a fully attention-based alternative to recurrent networks that has achieved state-of-the-art results across a range of NLP tasks. In this ...",
      "authors": [
        "Jesse Vig"
      ],
      "createdDate": "2019-06-07",
      "fullTextLicensed": true,
      "ids": {
        "arxiv": [
          "1906.04284"
        ]
      },
      "paperId": "5433133834159573273",
      "primaryId": "arxiv:1906.04284",
      "title": "Analyzing the Structure of Attention in a Transformer Language Model",
      "updateDate": "2019-06-20"
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `success` | Boolean flag indicating whether the search request completed successfully. |
| `partial` | Boolean flag indicating whether the returned data is a partial result set from the search pool. |
| `results[].paperId` | Unique string identifier for the paper, preserved for subsequent API operations. |
| `results[].primaryId` | Primary external identifier prefixed by source type, such as arXiv or PubMed ID. |
| `results[].title` | Full title of the paper or document. |
| `results[].abstract` | Summary text or abstract of the research paper. |
| `results[].authors[]` | Full name of a contributing author; omitted when author details are unavailable or for web-only results. |
| `results[].createdDate` | Initial publication or indexing date formatted as YYYY-MM-DD; omitted when unknown. |
| `results[].updateDate` | Date of the most recent revision or update formatted as YYYY-MM-DD; omitted when unknown. |
| `results[].fullTextLicensed` | Boolean indicating whether full text reading rights are licensed for the record. |

### Notes

- Date filters `from` and `to` require inclusive ISO date strings formatted as YYYY-MM-DD.
- Results prefixed with `web:` represent web-only links and omit author lists, creation dates, and update dates.
- Use the returned `paperId` values to fetch document content via [firecrawl/research-read](/apis/firecrawl/research-read) or discover citations via [firecrawl/research-related](/apis/firecrawl/research-related).
- Data comes from Firecrawl Research and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/research-search.json`](../../../catalog/models/firecrawl/research-search.json) · Store page: https://www.sandbase.ai/model/firecrawl/research-search
