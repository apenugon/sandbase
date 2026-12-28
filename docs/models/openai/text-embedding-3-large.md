# OpenAI: Text Embedding 3 Large API: pricing, parameters and code examples

`openai/text-embedding-3-large` · embedding model · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openai.md) · [Browse by type](../../../docs/INDEX.md#embedding) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openai%2Ftext-embedding-3-large#inspect)

**Price:** $0.13 input / $0 output per 1M tokens · **Modes:** sync

OpenAI text-embedding-3-large creates embeddings for semantic search, retrieval, clustering, and classification.

## Pricing

- Input **$0.13** / output **$0** per 1M tokens (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openai%2Ftext-embedding-3-large#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openai%2Ftext-embedding-3-large#sdk) first. Choose one example. Live calls may use quota or credits.

```bash
curl https://api.sandbase.ai/v1/embeddings \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/text-embedding-3-large", "input": "hello"}'
```
## Details

OpenAI text-embedding-3-large produces embeddings with up to 3072 dimensions.

---
Machine-readable: [`catalog/models/openai/text-embedding-3-large.json`](../../../catalog/models/openai/text-embedding-3-large.json) · Store page: https://www.sandbase.ai/model/openai/text-embedding-3-large
