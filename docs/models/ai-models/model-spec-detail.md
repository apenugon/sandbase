# AI Models Model Specification Details API: pricing, parameters and code examples

`ai-models/model-spec-detail` · data API · AI Models · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ai-models.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ai-models%2Fmodel-spec-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up technical specifications, context limits, and supported capabilities for an individual model using its provider and model identifiers.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fmodel-spec-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fmodel-spec-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ai-models/model-spec-detail", "provider_id": "openai", "model_id": "gpt-4o"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ai-models/model-spec-detail', {'provider_id': 'openai', 'model_id': 'gpt-4o'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ai-models/model-spec-detail", {
  "provider_id": "openai",
  "model_id": "gpt-4o"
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
	result, err := c.Run(ctx, "ai-models/model-spec-detail", sandbase.Params{
		"provider_id": "openai",
		"model_id": "gpt-4o",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ai-models/model-spec-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `model_id` | string | yes | The host's own model name, such as gpt-4o, the model_id on model_specs rows. An unknown model returns an empty result.  |
| `provider_id` | string | yes | Host identifier such as openai, the provider_id on each row.  |

## Details

This endpoint returns detailed technical metadata for a single model hosted by a given provider. Requests require both the host provider identifier and the exact model identifier. It serves reference specifications and does not run inference.

### Use cases

- Check context window size and output limits before routing user prompts.
- Verify whether a model supports function calling, attachments, or structured outputs.
- Inspect supported input and output data types such as text, images, and documents.
- Retrieve direct links to official vendor documentation for implementation details.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ai-models/model-spec-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"provider_id": "openai", "model_id": "gpt-4o"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `provider_id` | string | Yes | Host identifier such as openai, the provider_id on each row. |
| `model_id` | string | Yes | The host's own model name, such as gpt-4o, the model_id on model_specs rows. An unknown model returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "model_spec_detail",
  "platform": "ai_models",
  "results": {
    "attribution": "Models.dev Open-Source AI Model Database (https://models.dev), Copyright (c) 2025 models.dev, licensed under the MIT License.",
    "cache_read_price_per_m": 1.25,
    "context_length": 128000,
    "description": "Omni-era GPT for multimodal chat, practical coding, and general assistants",
    "doc_url": "https://platform.openai.com/docs/models",
    "family": "gpt",
    "input_modalities": [
      "text"
    ],
    "input_price_per_m": 2.5,
    "is_open_weight": false,
    "knowledge_cutoff": "2023-10",
    "license": "MIT",
    "max_output_tokens": 16384,
    "model_id": "gpt-4o",
    "name": "GPT-4o",
    "output_modalities": [
      "text"
    ],
    "output_price_per_m": 10,
    "platform": "ai_models",
    "provider_id": "openai",
    "provider_name": "OpenAI",
    "release_date": "2024-05-13",
    "source": "models_dev",
    "supports_attachments": true,
    "supports_reasoning": false,
    "supports_structured_output": true,
    "supports_tools": true,
    "updated_at": "2024-08-06"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.model_id` | The model identifier designated by the host platform. |
| `results.provider_id` | The identifier of the hosting company or infrastructure platform. |
| `results.context_length` | The maximum number of tokens allowed across prompt and conversation history. |
| `results.max_output_tokens` | The maximum number of tokens the model can generate in a single response. |
| `results.input_modalities[]` | An accepted data format for input prompts, such as text, image, or pdf. |
| `results.output_modalities[]` | A data format generated by the model in its response. |
| `results.supports_tools` | Indicates whether the model natively supports external tool and function execution. |
| `results.doc_url` | The web address for the provider's official model documentation. |

### Notes

- An unknown or mismatched model identifier returns an empty result object.
- Identifiers are exact text strings corresponding to standard host naming schemes.
- This query inspects catalog metadata and does not execute model inferences.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ai-models/model-spec-detail.json`](../../../catalog/models/ai-models/model-spec-detail.json) · Store page: https://www.sandbase.ai/model/ai-models/model-spec-detail
