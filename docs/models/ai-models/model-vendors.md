# AI Models Model Hosts API: pricing, parameters and code examples

`ai-models/model-vendors` · data API · AI Models · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ai-models.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ai-models%2Fmodel-vendors#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List AI model providers, their API endpoints, SDK configurations, and hosted model counts using optional search terms and sorting parameters.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fmodel-vendors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fmodel-vendors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ai-models/model-vendors"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ai-models/model-vendors', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ai-models/model-vendors", {});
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
	result, err := c.Run(ctx, "ai-models/model-vendors", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ai-models/model-vendors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort by model_count (default), open_weight_count, reasoning_count or name.  |
| `order` | string |  | desc (default) or asc.  |
| `keyword` | string |  | Part of a name or identifier, such as deep or cloud. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns AI model host listings including API base URLs, documentation links, and required environment variable keys. You can filter providers by name keywords and sort results by model availability metrics. Results return up to 20 providers per page.

### Use cases

- Discover API base URLs and credential environment variable keys for AI hosting providers.
- Compare platforms by total hosted model count, open-weight availability, and reasoning model counts.
- Identify supported client SDK package names to configure application connections.
- Search for specific model hosting platforms by name or identifier substring.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ai-models/model-vendors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `keyword` | string | No | Part of a name or identifier, such as deep or cloud. Optional. |
| `order` | string | No | desc (default) or asc. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Sort by model_count (default), open_weight_count, reasoning_count or name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "model_vendors",
  "count": 20,
  "next_page_token": "pt1.XSxzrH_FrzFJIWFyu5cS9t84LvC8zFmxAkm5aNZBW72o0ylhgbGSyFtcI7o0I8dAb7RxhiZkwFyWUGwoFkf9rvNsXHGcMyuNaAiMGNLupopDLHNqUnBQ_RZCzccCX9W725_VeHG3_88HQcXrGp-mOtHOu...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ai_models",
  "results": [
    {
      "api_base_url": "https://nano-gpt.com/api/v1",
      "attribution": "Models.dev Open-Source AI Model Database (https://models.dev), Copyright (c) 2025 models.dev, licensed under the MIT License.",
      "collected_at": "2026-12-27T14:44:41+00:00",
      "doc_url": "https://docs.nano-gpt.com",
      "env_vars": [
        "NANO_GPT_API_KEY"
      ],
      "license": "MIT",
      "model_count": 605,
      "npm_package": "@ai-sdk/openai-compatible",
      "open_weight_count": 324,
      "platform": "ai_models",
      "provider_id": "nano-gpt",
      "provider_name": "NanoGPT",
      "rank": 1,
      "reasoning_count": 455,
      "source": "models_dev",
      "total_count": 330
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].provider_id` | Unique string identifier for the model host. |
| `results[].provider_name` | Display name of the model hosting provider. |
| `results[].api_base_url` | Root URL for making requests to the provider's API. |
| `results[].doc_url` | URL linking to the provider's developer documentation. |
| `results[].env_vars[]` | Standard environment variable name used for the provider's API key. |
| `results[].npm_package` | Client SDK package identifier for integrating with the provider. |
| `results[].model_count` | Total count of models available through the provider. |
| `results[].open_weight_count` | Count of open-weight models available through the provider. |
| `results[].reasoning_count` | Count of reasoning models hosted by the provider. |
| `next_page_token` | Pagination token to pass in page_token on the next request. |

### Notes

- Results return up to 20 provider entries per request.
- To view the next page, pass the next_page_token string into page_token while keeping other parameters identical.
- Sort options include model_count, open_weight_count, reasoning_count, and name.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ai-models/model-vendors.json`](../../../catalog/models/ai-models/model-vendors.json) · Store page: https://www.sandbase.ai/model/ai-models/model-vendors
