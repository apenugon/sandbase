# Firecrawl Research Related API: pricing, parameters and code examples

`firecrawl/research-related` · data API · Firecrawl · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/firecrawl.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=firecrawl%2Fresearch-related#inspect)

**Price:** about $0.001 per call · **Modes:** sync

Find similar work, papers citing a seed or its references, ranked for your research question.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-related#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=firecrawl%2Fresearch-related#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "firecrawl/research-related", "paperId": "arxiv:1706.03762", "intent": "efficient attention for long sequences"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('firecrawl/research-related', {'paperId': 'arxiv:1706.03762', 'intent': 'efficient attention for long sequences'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("firecrawl/research-related", {
  "paperId": "arxiv:1706.03762",
  "intent": "efficient attention for long sequences"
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
	result, err := c.Run(ctx, "firecrawl/research-related", sandbase.Params{
		"paperId": "arxiv:1706.03762",
		"intent": "efficient attention for long sequences",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/firecrawl/research-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `k` | number |  | Maximum results to return.  |
| `mode` | string |  | Citation relationship. Defaults to similar.  |
| `anchor` | array |  | Additional indexed paper IDs.  |
| `intent` | string | yes | Question to rank related papers against.  |
| `rerank` | boolean |  | Apply additional reranking.  |
| `paperId` | string | yes | Indexed paperId returned by search. web: IDs cannot be inspected or read.  |

## Details

This API finds research papers related to an indexed seed paper and ranks them against a specific research question or intent. It requires an indexed paperId and an intent query string, with optional parameters to control result count, relationship mode, and reranking.

### Use cases

- Discovering follow-up work or citations relevant to a specific architecture or technique.
- Finding foundational references connected to a seed paper for a literature review.
- Retrieving papers that address a specific limitation mentioned in a seed paper.
- Expanding a research bibliography with papers ranked by relevance to a secondary topic.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/firecrawl/research-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paperId": "arxiv:1706.03762", "intent": "efficient attention for long sequences"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `paperId` | string | Yes | Indexed paperId returned by search. web: IDs cannot be inspected or read. |
| `intent` | string | Yes | Question to rank related papers against. |
| `k` | number | No | Maximum results to return. |
| `mode` | string | No | Citation relationship. Defaults to similar. |
| `anchor` | array<string> | No | Additional indexed paper IDs. |
| `rerank` | boolean | No | Apply additional reranking. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "poolSize": 40,
  "results": [
    {
      "abstract": "Deeper neural networks are more difficult to train. We present a residual learning framework to ease the training of networks that are substantially deeper t...",
      "authors": [
        "Kaiming He"
      ],
      "createdDate": "2015-12-10",
      "fullTextLicensed": true,
      "ids": {
        "arxiv": [
          "1512.03385"
        ]
      },
      "paperId": "3833055485102596435",
      "primaryId": "arxiv:1512.03385",
      "signals": {
        "articleRank": 844.0585841798509,
        "seedOverlap": 0,
        "semantic": 0,
        "structural": 8.158497692491533
      },
      "title": "Deep Residual Learning for Image Recognition",
      "updateDate": "2015-12-11"
    }
  ],
  "success": true,
  "truncated": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `poolSize` | The total number of candidate papers evaluated before filtering or truncation. |
| `success` | Whether the related paper search completed successfully. |
| `truncated` | Boolean flag indicating if the returned list was capped by the requested limit. |
| `results[].paperId` | Unique numeric identifier for the paper to be reused in follow-up calls. |
| `results[].primaryId` | Canonical identifier prefix and accession number, such as an arXiv ID. |
| `results[].title` | The complete title of the research paper. |
| `results[].abstract` | Text summary of the paper's contents and findings. |
| `results[].authors[]` | Names of individual authors credited on the paper. |
| `results[].createdDate` | Publication or submission date in YYYY-MM-DD format, omitted when unknown. |
| `results[].signals.structural` | Score measuring graph and citation proximity to the seed paper. |

### Notes

- Use indexed identifiers from [firecrawl/research-search](/apis/firecrawl/research-search) as the paperId; web: IDs cannot be inspected or read.
- Metadata fields like authors, createdDate, and updateDate are omitted when unknown and are never present on web: link results.
- You can inspect paper metadata using [firecrawl/research-inspect](/apis/firecrawl/research-inspect) or fetch paper content using [firecrawl/research-read](/apis/firecrawl/research-read) with the returned paperId.
- Data comes from Firecrawl Research and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/firecrawl/research-related.json`](../../../catalog/models/firecrawl/research-related.json) · Store page: https://www.sandbase.ai/model/firecrawl/research-related
