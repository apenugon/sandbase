# AI Models Cloud Model Pricing Details API: pricing, parameters and code examples

`ai-models/cloud-pricing-detail` · data API · AI Models · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ai-models.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ai-models%2Fcloud-pricing-detail#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up token rates, context limits, deprecation dates, and supported capabilities for a specific deployment using its model key.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fcloud-pricing-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fcloud-pricing-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ai-models/cloud-pricing-detail", "model_key": "gpt-4o"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ai-models/cloud-pricing-detail', {'model_key': 'gpt-4o'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ai-models/cloud-pricing-detail", {
  "model_key": "gpt-4o"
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
	result, err := c.Run(ctx, "ai-models/cloud-pricing-detail", sandbase.Params{
		"model_key": "gpt-4o",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ai-models/cloud-pricing-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `model_key` | string | yes | Deployment key such as gpt-4o or azure/gpt-4o, the model_key on cloud_pricing rows. An unknown key returns an empty result.  |

## Details

This endpoint returns technical and financial specifications for a single model deployment, including standard, batch, and cache token rates alongside context limits. It also details lifecycle information such as deprecation schedules and feature flags like tool use and vision. Requests require an exact deployment key string.

### Use cases

- Check maximum input and output token limits prior to routing prompts to an endpoint.
- Determine whether a model supports specific capabilities like structured output, tools, or vision.
- Retrieve scheduled deprecation dates and designated successor keys for migration planning.
- Estimate processing expenditure across standard, batch, and cached token tiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ai-models/cloud-pricing-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"model_key": "gpt-4o"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `model_key` | string | Yes | Deployment key such as gpt-4o or azure/gpt-4o, the model_key on cloud_pricing rows. An unknown key returns an empty result. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cloud_pricing_detail",
  "platform": "ai_models",
  "results": {
    "attribution": "LiteLLM Model Prices & Context Window Catalog (https://github.com/BerriAI/litellm), licensed under the MIT License.",
    "batch_input_price_per_m": 1.25,
    "batch_output_price_per_m": 5,
    "cache_read_price_per_m": 1.25,
    "deprecation_date": "2027-01-14",
    "input_price_per_m": 2.5,
    "license": "MIT",
    "max_input_tokens": 128000,
    "max_output_tokens": 16384,
    "mode": "chat",
    "model_key": "gpt-4o",
    "output_price_per_m": 10,
    "platform": "ai_models",
    "provider_id": "openai",
    "source": "litellm",
    "source_url": "https://developers.openai.com/api/docs/pricing",
    "successor_model": "gpt-6-luna",
    "supports_prompt_caching": true,
    "supports_reasoning": false,
    "supports_structured_output": true,
    "supports_tools": true,
    "supports_vision": true
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.model_key` | The unique identifier of the model deployment. |
| `results.provider_id` | The identifier of the provider or service host. |
| `results.input_price_per_m` | The standard rate charged per million input tokens. |
| `results.output_price_per_m` | The standard rate charged per million output tokens. |
| `results.max_input_tokens` | The maximum input context window size in tokens. |
| `results.max_output_tokens` | The maximum generation limit in tokens for a single response. |
| `results.deprecation_date` | The scheduled retirement date for the model deployment. |
| `results.successor_model` | The key of the recommended replacement model after deprecation. |
| `results.supports_vision` | Boolean flag indicating whether the deployment accepts image inputs. |

### Notes

- Input keys must match exact deployment identifiers, such as standalone names or provider-prefixed strings.
- An unknown or invalid model key returns an empty result object.
- This endpoint returns catalog metadata and does not execute model inference.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ai-models/cloud-pricing-detail.json`](../../../catalog/models/ai-models/cloud-pricing-detail.json) · Store page: https://www.sandbase.ai/model/ai-models/cloud-pricing-detail
