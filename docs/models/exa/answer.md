# Exa Question Answering API: pricing, parameters and code examples

`exa/answer` · data API · Exa · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/exa.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=exa%2Fanswer#inspect)

**Price:** $0.0075 per call · **Modes:** sync

Returns direct answers and cited web sources for a given query. Supports custom retrieval modes, optional full page text, and structured schema definitions.

## Pricing

- **$0.0075 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=exa%2Fanswer#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=exa%2Fanswer#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Ask a question in `query`. For ranked links use [Exa Search](search.md#call-it). For the text of a known page use [Exa Contents](contents.md#call-it).

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "exa/answer", "query": "Which manufacturers had the top three global EV sales in 2025?"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('exa/answer', {'query': 'Which manufacturers had the top three global EV sales in 2025?'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("exa/answer", {
  "query": "Which manufacturers had the top three global EV sales in 2025?"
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
	result, err := c.Run(ctx, "exa/answer", sandbase.Params{
		"query": "Which manufacturers had the top three global EV sales in 2025?",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/exa/answer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `text` | boolean |  | Include the full page text of each citation.  |
| `type` | string |  | Retrieval mode used to gather sources before answering. one of: `auto`, `fast`, `instant`, `deep-lite`, `deep`, `deep-reasoning` |
| `query` | string | yes | The question to answer.  |
| `outputSchema` | object |  | JSON Schema for a structured answer output.  |

## Details

Ask a question and get a short answer grounded in live web search, with the sources Exa used as citations (title, URL, publish date). Optionally return a structured answer that follows your JSON Schema.

### Use cases

- Answer factual questions in an agent with cited sources.
- Extract structured facts with `outputSchema`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/exa/answer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "OpenAI"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | The question to answer. |
| `outputSchema` | object | No | JSON Schema for a structured answer output. |
| `text` | boolean | No | Include the full page text of each citation. |
| `type` | string | No | Retrieval mode used to gather sources before answering. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "answer": "OpenAI is an American artificial intelligence public benefit corporation based i…",
  "citations": [
    {
      "author": "Unauthorized hacks",
      "id": "https://en.wikipedia.org/wiki/OpenAI",
      "publishedDate": "2026-10-27T00:00:00.000Z",
      "title": "OpenAI",
      "url": "https://en.wikipedia.org/wiki/OpenAI"
    }
  ],
  "requestId": "f07f69f06d8753ed462b91b73130a835"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `answer` | The answer text, or an object when `outputSchema` is set. |
| `citations[]` | Sources: `title`, `url`, `publishedDate`, `author`, and `text` when requested. |

### Notes

- Set `text: true` to include each citation's page text, for example to verify the answer.

### Pricing

$0.0075 per successful call. Failed calls, including lookups whose target does not exist, are not charged. It is included in the daily free quota of each organization.

---
Machine-readable: [`catalog/models/exa/answer.json`](../../../catalog/models/exa/answer.json) · Store page: https://www.sandbase.ai/model/exa/answer
