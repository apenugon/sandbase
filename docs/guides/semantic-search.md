# Build semantic document search with text embeddings

[简体中文](semantic-search.zh-CN.md) · [Project home](../../README.md) · [Embedding models](../INDEX.md#embedding)

A user might ask “How do I install it?” when the right section is called “Quick start”. Embeddings can help retrieve related passages even without matching words. Test the ranking logic locally before spending credits.

## Choose a model

Run these commands from the repository root to compare input prices and inspect the endpoint and fields.

```sh
python3 examples/python/import_catalog.py --type embedding --price-sort input
python3 examples/python/import_catalog.py --show openai/text-embedding-3-large
```

[Compare snapshot prices](https://sandbaseai.github.io/cli/catalog/#filters=type=embedding&sort=input) in the same unit. At an illustrative USD 0.10 per million input tokens, 100,000 input tokens cost USD 0.01. Include indexing and subsequent queries in the budget.

## Check ranking with the Python standard library

These hand-written vectors demonstrate cosine similarity. The example runs offline without an SDK or key.

```python
from math import hypot

def similarity(a, b):
    if len(a) != len(b) or not hypot(*a) or not hypot(*b):
        raise ValueError("Expected nonzero vectors of equal length")
    return sum(x * y for x, y in zip(a, b)) / (hypot(*a) * hypot(*b))

query = [1.0, 0.1]
docs = {"installation": [0.9, 0.2], "pricing": [0.1, 1.0]}
scores = {name: similarity(query, vector) for name, vector in docs.items()}
print(max(scores, key=scores.get))
```

Expect `installation`. If a vector has zero length or the dimensions differ, inspect the source data. Avoid padding or truncating vectors to mix results from different models.

## Use real passages

1. Pick one model and follow the [OpenAI](../models/openai/text-embedding-3-large.md#call-it) or [Alibaba](../models/alibaba/text-embedding-v4.md#call-it) examples. Live requests may incur charges.
2. Split each document by heading. Retain the source and passage ID. Send `model` and `input` to `POST /v1/embeddings`. For one text, read `data[0].embedding`.
3. Embed queries and passages with the same model and dimension settings. Replace `docs` and `query` with these vectors. Rebuild the index when switching models.
4. Test several questions with known answers. Check whether the right passage appears in the top three. If it does not, check whether the passage contains enough context.

[Offline catalog and snapshot dates](offline-catalog.md) · [API key setup](https://sandbaseai.github.io/cli/api-key/)
