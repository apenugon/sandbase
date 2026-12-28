# OpenAI: Text Embedding 3 Large API: pricing, parameters and code examples

`openai/text-embedding-3-large` · embedding model · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openai.md) · [Browse by type](../../../docs/INDEX.md#embedding) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openai%2Ftext-embedding-3-large#inspect)

**Price:** $0.13 per 1M input tokens · **Modes:** sync

OpenAI text-embedding-3-large creates embeddings for semantic search, retrieval, clustering, and classification.

## Pricing

- **$0.13** per 1M input tokens (USD). Only input tokens are billed.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openai%2Ftext-embedding-3-large#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openai%2Ftext-embedding-3-large#sdk) first. Choose one example. Live calls may use quota or credits.

Send text in `input`. Read the first vector at `data[0].embedding`.

**curl**

```bash
curl https://api.sandbase.ai/v1/embeddings \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/text-embedding-3-large", "input": "hello"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().request("POST", "/v1/embeddings", {'model': 'openai/text-embedding-3-large', 'input': 'hello'})
print(result["data"][0]["embedding"])
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().request("POST", "/v1/embeddings", {"model": "openai/text-embedding-3-large", "input": "hello"});
console.log(result.data[0].embedding);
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
	var result map[string]any
	err = c.Do(ctx, "POST", "/v1/embeddings", sandbase.Params{"model": "openai/text-embedding-3-large", "input": "hello"}, &result)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

## Details

OpenAI text-embedding-3-large produces embeddings with up to 3072 dimensions.

---
Machine-readable: [`catalog/models/openai/text-embedding-3-large.json`](../../../catalog/models/openai/text-embedding-3-large.json) · Store page: https://www.sandbase.ai/model/openai/text-embedding-3-large
