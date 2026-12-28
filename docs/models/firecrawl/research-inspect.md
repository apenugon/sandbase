# Firecrawl Research Inspect API: pricing, parameters and code examples

`firecrawl/research-inspect` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Fresearch-inspect#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Read a paper's metadata and abstract without retrieving full text.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-inspect#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-inspect#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/research-inspect", "paperId": "arxiv:1706.03762"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/research-inspect', {'paperId': 'arxiv:1706.03762'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/research-inspect", {
  "paperId": "arxiv:1706.03762"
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
	result, err := c.Run(ctx, "firecrawl/research-inspect", sandbase.Params{
		"paperId": "arxiv:1706.03762",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/research-inspect` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `paperId` | string | yes | Indexed paperId returned by search. web: IDs cannot be inspected or read.  |

## Details

The Firecrawl Research Inspect API returns canonical metadata and the abstract for an indexed research paper without fetching the full document text. It requires a single paper identifier, such as an arXiv ID or internal ID obtained from search results.

### Use cases

- Displaying paper summaries, publication dates, and author lists in an academic search dashboard.
- Verifying a paper's category classifications before categorizing it in an internal library.
- Previewing paper abstracts before deciding whether to extract full article contents.
- Looking up canonical external identifiers, such as arXiv IDs, using an internal indexed paper ID.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/research-inspect" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paperId": "arxiv:1706.03762"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `paperId` | string | Yes | Indexed paperId returned by search. web: IDs cannot be inspected or read. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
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
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `paper.paperId` | The unique internal identifier assigned to the indexed paper. |
| `paper.title` | The title of the academic paper. |
| `paper.abstract` | The text of the paper's abstract. |
| `paper.authors` | A comma-separated string listing the authors of the paper. |
| `paper.categories[]` | Subject category codes assigned to the paper, such as arXiv classification tags. |
| `paper.createdDate` | The initial publication date of the paper in YYYY-MM-DD format. |
| `paper.updateDate` | The date when the paper record was last modified in YYYY-MM-DD format. |
| `paper.ids.arxiv[]` | The external arXiv accession identifiers associated with the paper. |
| `success` | A boolean indicating whether the metadata lookup completed successfully. |

### Notes

- The paperId parameter accepts indexed paper IDs or prefixed external IDs (such as arxiv:1706.03762), but IDs with the web: prefix cannot be inspected.
- Use [firecrawl/research-search](/apis/firecrawl/research-search) to find valid paper IDs based on keyword queries.
- If you need the full body text instead of just the abstract and metadata, use [firecrawl/research-read](/apis/firecrawl/research-read).
- Data comes from Firecrawl Research and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/research-inspect.json`](../../../catalog/models/firecrawl/research-inspect.json) · Store page: https://www.sandbase.ai/model/firecrawl/research-inspect
