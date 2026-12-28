# Firecrawl Research Read API: pricing, parameters and code examples

`firecrawl/research-read` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Fresearch-read#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Retrieve paper passages relevant to a question.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-read#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-read#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/research-read", "paperId": "arxiv:1706.03762", "query": "multi-head attention"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/research-read', {'paperId': 'arxiv:1706.03762', 'query': 'multi-head attention'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/research-read", {
  "paperId": "arxiv:1706.03762",
  "query": "multi-head attention"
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
	result, err := c.Run(ctx, "firecrawl/research-read", sandbase.Params{
		"paperId": "arxiv:1706.03762",
		"query": "multi-head attention",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/research-read` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `k` | number |  | Maximum results to return.  |
| `query` | string | yes | Question or search phrase.  |
| `paperId` | string | yes | Indexed paperId returned by search. web: IDs cannot be inspected or read.  |

## Details

This API retrieves full-text excerpts from an academic paper that match a specific question or search query, returning them inside an envelope containing paper metadata. It requires an indexed paper identifier and a query string, with an optional limit on the number of passages returned.

### Use cases

- Extracting specific methodologies or algorithm descriptions from a known research paper.
- Retrieving factual quotes and evidence from a study to answer a user question.
- Locating mentions of specific benchmark results or datasets within an arXiv article.
- Supplying grounded source passages to generative language models for academic question answering.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/research-read" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paperId": "arxiv:1706.03762", "query": "multi-head attention"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `paperId` | string | Yes | Indexed paperId returned by search. web: IDs cannot be inspected or read. |
| `query` | string | Yes | Question or search phrase. |
| `k` | number | No | Maximum results to return. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "fullText": "indexed",
  "paper": {
    "abstract": "The dominant sequence transduction models are based on complex recurrent or convolutional neural networks in an encoder-decoder configuration. The best perfo...",
    "authors": "Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Lukasz Kaiser, Illia Polosukhin",
    "categories": [
      "cs.CL"
    ],
    "createdDate": "2017-06-12",
    "ids": {
      "arxiv": [
        "1706.03762"
      ]
    },
    "paperId": "8319239866974784291",
    "title": "Attention Is All You Need",
    "updateDate": "2023-08-03"
  },
  "paperId": "8319239866974784291",
  "passages": [
    {
      "text": "Multi-head attention allows the model to jointly attend to information from different representation\nsubspaces at different positions. With a single attentio..."
    }
  ],
  "query": "multi-head attention",
  "success": true,
  "textOffset": 0,
  "textSource": "arxiv"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `fullText` | Indicates the availability status of the document's full body text, such as "indexed". |
| `paper.title` | The full title of the research paper. |
| `paper.authors` | Comma-separated string listing the authors of the paper. |
| `paper.abstract` | The summary abstract of the paper. |
| `paper.categories[]` | Academic subject categories assigned to the publication, such as arXiv topic codes. |
| `paper.createdDate` | The initial publication or submission date in YYYY-MM-DD format. |
| `passages[].text` | An extracted snippet from the paper text identified as relevant to the query. |
| `success` | Boolean flag indicating whether the request successfully resolved and returned data. |

### Notes

- Paper identifiers should be indexed IDs (such as "arxiv:1706.03762") typically retrieved from [firecrawl/research-search](/apis/firecrawl/research-search); IDs prefixed with "web:" cannot be read.
- Use the optional "k" parameter to control the maximum number of relevant passages returned.
- An empty "passages" array indicates that no content matched the query, not that the paper failed to index or load.
- To view general paper details, references, and citations without running a passage search, use [firecrawl/research-inspect](/apis/firecrawl/research-inspect).
- Data comes from Firecrawl Research and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/research-read.json`](../../../catalog/models/firecrawl/research-read.json) · Store page: https://www.sandbase.ai/model/firecrawl/research-read
