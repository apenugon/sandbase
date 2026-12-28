# Arxiv New Papers in Category API: pricing, parameters and code examples

`arxiv/category-papers` · data API · Arxiv · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/arxiv.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=arxiv%2Fcategory-papers#inspect)

**Price:** $0.027604 per run in this example (actual price may vary) · **Modes:** sync

List newly submitted research papers from a specified arXiv subject category. Returns article titles, abstracts, authors, category classifications, and PDF links.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.027604 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.027604)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=arxiv%2Fcategory-papers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=arxiv%2Fcategory-papers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "arxiv/category-papers", "category": "cs.AI"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('arxiv/category-papers', {'category': 'cs.AI'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("arxiv/category-papers", {
  "category": "cs.AI"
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
	result, err := c.Run(ctx, "arxiv/category-papers", sandbase.Params{
		"category": "cs.AI",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/arxiv/category-papers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category` | string | yes | An arXiv subject category code such as cs.AI, cs.CL, cs.LG, cs.CV or stat.ML.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no…  |

## Details

Retrieve the newest preprints submitted to an arXiv category, returning 20 papers per page ordered by submission time. Each result includes the paper's title, abstract summary, author list, subject tags, versioned identifier, and direct PDF link. The call requires a category code and supports cursor-based pagination for browsing older submissions.

### Use cases

- Track daily preprint submissions in machine learning or computer vision.
- Build an automated reading feed for specialized academic research topics.
- Index newly submitted scientific abstracts into a semantic search database.
- Analyze submission volumes and author activity across arXiv subject categories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/arxiv/category-papers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"category": "cs.AI"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category` | string | Yes | An arXiv subject category code such as cs.AI, cs.CL, cs.LG, cs.CV or stat.ML. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call; the last page has no next_page_token. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "category_papers",
  "count": 20,
  "next_page_token": "pt1.yT7BvBaNwNkV2oLMftMJLlYS2iYHzRT7u9kyhBy9QFFN5ZW9h7et7_C4iWk1Frxq02cN3c3BeikqpzhlI-CweCGEp3f2VU5cjCydgBLCD5PdjJHvNNNXqp8tZqSpaKowFAsJ0Xw9_xcedfXHEQQVet0X1...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "arxiv",
  "results": [
    {
      "authors": [
        "Kiymet Akdemir"
      ],
      "categories": [
        "cs.CV"
      ],
      "collected_at": "2026-12-27T14:47:30+00:00",
      "id": "2612.41455v1",
      "pdf_url": "https://arxiv.org/pdf/2612.41455v1",
      "platform": "arxiv",
      "posted_at": "2026-12-24T18:59:54+00:00",
      "primary_category": "cs.CV",
      "rank": 1,
      "summary": "Autoregressive world models turn a single reference image into an explorable environment, generating unseen content chunk by chunk as the user navigates. How...",
      "title": "WorldShop: Training-Free Scene Editing for Interactive World Models",
      "total_count": 221980,
      "updated_at": "2026-12-24T18:59:54+00:00",
      "url": "https://arxiv.org/abs/2612.41455v1"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique arXiv paper identifier including its version number. |
| `results[].title` | The full title of the paper. |
| `results[].summary` | The abstract summarizing the research. |
| `results[].authors[]` | Name of a contributing author. |
| `results[].categories[]` | All arXiv category codes assigned to the paper. |
| `results[].primary_category` | The primary subject category code assigned to the paper. |
| `results[].pdf_url` | Direct URL to the PDF version of the paper. |
| `results[].posted_at` | Timestamp marking when the paper was initially submitted. |
| `results[].total_count` | Total number of papers found in the specified category. |
| `next_page_token` | Token to pass into page_token on the next request to retrieve the following page. |

### Notes

- The category parameter accepts standard arXiv codes such as cs.AI, cs.LG, or stat.ML.
- Each page returns up to 20 paper records.
- To fetch subsequent pages, pass next_page_token as the page_token parameter; the final page omits this field.

### Pricing

$0.027604 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/arxiv/category-papers.json`](../../../catalog/models/arxiv/category-papers.json) · Store page: https://www.sandbase.ai/model/arxiv/category-papers
