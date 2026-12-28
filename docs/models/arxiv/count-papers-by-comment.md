# arXiv Count Papers By Comment API: pricing, parameters and code examples

`arxiv/count-papers-by-comment` · data API · arXiv · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/arxiv-2.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=arxiv%2Fcount-papers-by-comment#inspect)

**Price:** $0.09 per call · **Modes:** sync

Searches arXiv for papers matching a keyword query that were originally announced in a given calendar month and whose author comments contain a given phrase, and returns the matching papers with their count.

## Pricing

- **$0.09 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=arxiv%2Fcount-papers-by-comment#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=arxiv%2Fcount-papers-by-comment#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "arxiv/count-papers-by-comment", "month": "2026-10", "query": "neural network", "phrase": "accepted"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('arxiv/count-papers-by-comment', {'month': '2026-10', 'query': 'neural network', 'phrase': 'accepted'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("arxiv/count-papers-by-comment", {
  "month": "2026-10",
  "query": "neural network",
  "phrase": "accepted"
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
	result, err := c.Run(ctx, "arxiv/count-papers-by-comment", sandbase.Params{
		"month": "2026-10",
		"query": "neural network",
		"phrase": "accepted",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/arxiv/count-papers-by-comment` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `month` | string | yes | Announcement month in YYYY-MM form; papers originally announced on arXiv in that month are considered  |
| `query` | string | yes | Keyword query searched across all paper fields (title, abstract, authors, etc.), e.g. neural network  |
| `phrase` | string | yes | Word or phrase that must appear in the paper's author comments, matched case-insensitively as whole words, e.g. accepted at  |

## Details

Searches arXiv for papers matching a keyword query that were originally announced in a given calendar month and whose author comments contain a given phrase, and returns the matching papers with their count.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/run" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model": "arxiv/count-papers-by-comment", "month": "2026-10", "query": "neural network", "phrase": "accepted"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `month` | string | Yes | Announcement month in YYYY-MM form; papers originally announced on arXiv in that month are considered |
| `phrase` | string | Yes | Word or phrase that must appear in the paper's author comments, matched case-insensitively as whole words, e.g. accepted at |
| `query` | string | Yes | Keyword query searched across all paper fields (title, abstract, authors, etc.), e.g. neural network |

### Pricing

Flat $0.09 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/arxiv/count-papers-by-comment.json`](../../../catalog/models/arxiv/count-papers-by-comment.json) · Store page: https://www.sandbase.ai/model/arxiv/count-papers-by-comment
