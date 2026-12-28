# Alibaba Text Embedding v4 API: pricing, parameters and code examples

`alibaba/text-embedding-v4` · embedding model · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/alibaba.md) · [Browse by type](../../../docs/INDEX.md#embedding) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=alibaba%2Ftext-embedding-v4#inspect)

**Price:** $0.1 per 1M input tokens · **Modes:** sync

Alibaba Cloud Model Studio text-embedding-v4 is a Qwen3-Embedding series text embedding model for semantic search, retrieval-augmented generation, clustering, classification, and multilingual code/text retrieval. It supports configurable output dimensions and OpenAI-compatible embeddings requests.

## Pricing

- **$0.1** per 1M input tokens (USD). Only input tokens are billed.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Ftext-embedding-v4#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=alibaba%2Ftext-embedding-v4#sdk) first. Choose one example. Live calls may use quota or credits.

Send text in `input`. Read the first vector at `data[0].embedding`.

**curl**

```bash
curl https://api.sandbase.ai/v1/embeddings \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/text-embedding-v4", "input": "hello"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().request("POST", "/v1/embeddings", {'model': 'alibaba/text-embedding-v4', 'input': 'hello'})
print(result["data"][0]["embedding"])
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().request("POST", "/v1/embeddings", {"model": "alibaba/text-embedding-v4", "input": "hello"});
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
	err = c.Do(ctx, "POST", "/v1/embeddings", sandbase.Params{"model": "alibaba/text-embedding-v4", "input": "hello"}, &result)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

## Details

Alibaba text-embedding-v4 converts text into dense vectors for semantic search, RAG, clustering, classification, and multilingual retrieval. It belongs to the Qwen3-Embedding series and supports configurable output dimensions: 2048, 1536, 1024, 768, 512, 256, 128, and 64.

---
Machine-readable: [`catalog/models/alibaba/text-embedding-v4.json`](../../../catalog/models/alibaba/text-embedding-v4.json) · Store page: https://www.sandbase.ai/model/alibaba/text-embedding-v4
