# AI Models Model Specifications API: pricing, parameters and code examples

`ai-models/model-specs` · data API · AI Models · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ai-models.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ai-models%2Fmodel-specs#inspect)

**Price:** $0.012 per run in this example (actual price may vary) · **Modes:** sync

List technical specifications, supported features, and token rate parameters for artificial intelligence models across hosting providers. Filter listings by provider, modality, context window size, or functional capabilities.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.012 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.012)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fmodel-specs#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fmodel-specs#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ai-models/model-specs"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ai-models/model-specs', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ai-models/model-specs", {});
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
	result, err := c.Run(ctx, "ai-models/model-specs", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ai-models/model-specs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort by release_date (default), context_length, input_price, output_price or name.  |
| `order` | string |  | desc or asc. Sorting by price takes only asc, because models without a price would fill the first pages.  |
| `keyword` | string |  | Search word such as claude or deepseek, up to 100 characters. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |
| `min_context` | integer |  | Smallest context length in tokens, such as 200000.  |
| `provider_id` | string |  | Host identifier such as openai, the provider_id on each row.  |
| `input_modality` | string |  | Input type the model must accept: text, image, audio, video or pdf.  |
| `is_open_weight` | string |  | true for open-weight models only, false for the others.  |
| `supports_tools` | string |  | true for models with tool calling, false for those without.  |
| `supports_reasoning` | string |  | true for models with reasoning, false for those without.  |
| `max_input_price_per_m` | string |  | Highest input price in US dollars per million tokens, such as 0.5.  |
| `supports_structured_output` | string |  | true for models with structured output, false for those without.  |

## Details

This endpoint returns detailed specifications for artificial intelligence models categorized by hosting provider. Users can filter listings by provider identifier, accepted input modalities, minimum context lengths, and support for tools or reasoning. Results deliver up to 20 models per response ordered by release date or user-selected criteria.

### Use cases

- Find models that support tool calling and structured output with context windows above 100,000 tokens.
- Compare token consumption rates for a single model family across different hosting providers.
- Identify open-weight models capable of processing multimodal image and video inputs.
- Filter for recently released models equipped with native reasoning capabilities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ai-models/model-specs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `input_modality` | string | No | Input type the model must accept: text, image, audio, video or pdf. |
| `is_open_weight` | string | No | true for open-weight models only, false for the others. |
| `keyword` | string | No | Search word such as claude or deepseek, up to 100 characters. Optional. |
| `max_input_price_per_m` | string | No | Highest input price in US dollars per million tokens, such as 0.5. |
| `min_context` | integer | No | Smallest context length in tokens, such as 200000. |
| `order` | string | No | desc or asc. Sorting by price takes only asc, because models without a price would fill the first pages. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `provider_id` | string | No | Host identifier such as openai, the provider_id on each row. |
| `sort` | string | No | Sort by release_date (default), context_length, input_price, output_price or name. |
| `supports_reasoning` | string | No | true for models with reasoning, false for those without. |
| `supports_structured_output` | string | No | true for models with structured output, false for those without. |
| `supports_tools` | string | No | true for models with tool calling, false for those without. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "model_specs",
  "count": 20,
  "next_page_token": "pt1.alMUVGhioaTbmSM18cZZzKLjZB7U9qgzXibvY8FgSSBxpPxCGPV4mGuysqP-meG4rUu9xyJlFZ3p5BV-N5VOS4dTF9DWpQRU0sWW1U5woxUPsQU9FJVmcm1vBxw43uze6UhLbZatLNEAhMjF20CB-h0YT...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ai_models",
  "results": [
    {
      "attribution": "Models.dev Open-Source AI Model Database (https://models.dev), Copyright (c) 2025 models.dev, licensed under the MIT License.",
      "cache_read_price_per_m": 0.06,
      "collected_at": "2026-12-27T14:44:41+00:00",
      "context_length": 262144,
      "description": "Native multimodal hybrid-linear MoE model with 564B total and 25B active parameters for scientific reasoning, coding, document understanding, and agent workf...",
      "family": "ling-flash",
      "input_modalities": [
        "text"
      ],
      "input_price_per_m": 0.3,
      "is_open_weight": true,
      "license": "MIT",
      "max_output_tokens": 262144,
      "model_id": "inclusionAI/Ling-3.3-flash",
      "name": "Ling 3.3 Flash",
      "output_modalities": [
        "text"
      ],
      "output_price_per_m": 0.9,
      "platform": "ai_models",
      "provider_id": "deepinfra",
      "provider_name": "Deep Infra",
      "rank": 1,
      "release_date": "2026-12-26",
      "source": "models_dev",
      "supports_attachments": true,
      "supports_reasoning": true,
      "supports_structured_output": true,
      "supports_tools": true,
      "total_count": 10871,
      "updated_at": "2026-12-26"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].model_id` | Identifier of the model as registered with the host provider. |
| `results[].provider_id` | Slug identifying the hosting provider serving the model. |
| `results[].context_length` | Total maximum context window size measured in tokens. |
| `results[].input_modalities[]` | Input data format accepted by the model, such as text, image, or video. |
| `results[].is_open_weight` | Indicates whether the model weights are publicly available. |
| `results[].supports_tools` | Indicates whether the model supports tool calling or function execution. |
| `results[].supports_reasoning` | Indicates whether the model possesses specialized reasoning capabilities. |
| `next_page_token` | Opaque string passed into subsequent requests to retrieve the next page of results. |

### Notes

- Responses deliver 20 records per page, sorted by release date descending by default.
- Pass next_page_token into page_token on subsequent requests with all other parameters unchanged to advance through pages.
- Paging halts after 100 pages, requiring targeted filter parameters to access models further in the catalog.
- Sorting by token rates allows only ascending order to keep models without listed rates from dominating early pages.

### Pricing

$0.012 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ai-models/model-specs.json`](../../../catalog/models/ai-models/model-specs.json) · Store page: https://www.sandbase.ai/model/ai-models/model-specs
