# AI Models Cloud Platform Directory API: pricing, parameters and code examples

`ai-models/cloud-vendors` · data API · AI Models · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/ai-models.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=ai-models%2Fcloud-vendors#inspect)

**Price:** $0.0045 per run in this example (actual price may vary) · **Modes:** sync

List AI cloud platforms with model counts by capability and input token cost metrics. Filter by provider keyword and sort by model inventory or name.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.0045 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.0045)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fcloud-vendors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=ai-models%2Fcloud-vendors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ai-models/cloud-vendors"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ai-models/cloud-vendors', {})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("ai-models/cloud-vendors", {});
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
	result, err := c.Run(ctx, "ai-models/cloud-vendors", sandbase.Params{})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/ai-models/cloud-vendors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort by model_count (default), chat_count or name.  |
| `order` | string |  | desc (default) or asc.  |
| `keyword` | string |  | Part of a name or identifier, such as deep or cloud. Optional.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns cloud platforms that host artificial intelligence models along with breakdowns of model types such as chat, vision, and reasoning. It provides the minimum and average input rates per million tokens for each platform. Queries accept optional keyword filtering, sorting options, and pagination tokens.

### Use cases

- Compare available model counts across different cloud hosting providers.
- Find platforms offering vision or reasoning models.
- Evaluate minimum and average input token rates across infrastructure providers.
- Look up specific cloud platforms by name or partial identifier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ai-models/cloud-vendors" \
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
| `sort` | string | No | Sort by model_count (default), chat_count or name. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "cloud_vendors",
  "count": 20,
  "next_page_token": "pt1.gEVO_Mmxv-zCMJ7Eqqoq9jEdL1D8wHhCqvxXqlODZv1Ose3IWzFOjHFu2LUAUYXAA_z41FGKo8_MJ6axw4IDD8EkBwxJJ93PwpVM5_P_ZaZSwdVntolrGx42rGMvVVyi6ZfD78Dp90hq69ngzLE-VGHdE...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "ai_models",
  "results": [
    {
      "attribution": "LiteLLM Model Prices & Context Window Catalog (https://github.com/BerriAI/litellm), licensed under the MIT License.",
      "avg_input_price_per_m": 1.316667,
      "chat_count": 1,
      "collected_at": "2026-12-27T14:44:47+00:00",
      "deprecated_count": 36,
      "embedding_count": 0,
      "license": "MIT",
      "min_input_price_per_m": 0.4,
      "model_count": 1134,
      "platform": "ai_models",
      "provider_id": "fal_ai",
      "rank": 1,
      "reasoning_count": 1,
      "source": "litellm",
      "total_count": 173,
      "vision_count": 490
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].provider_id` | Unique identifier for the cloud platform. |
| `results[].model_count` | Total number of cataloged models offered by the platform. |
| `results[].chat_count` | Count of chat-oriented models hosted on the platform. |
| `results[].vision_count` | Count of vision-capable models hosted on the platform. |
| `results[].reasoning_count` | Count of reasoning-capable models hosted on the platform. |
| `results[].min_input_price_per_m` | Lowest input rate in US dollars per million tokens for models on this platform. |
| `results[].avg_input_price_per_m` | Average input rate in US dollars per million tokens across models on this platform. |
| `next_page_token` | Cursor token passed to subsequent requests to fetch the next page of results. |

### Notes

- Responses contain up to 20 platforms per page.
- To access subsequent pages, supply the returned next_page_token value as the page_token parameter with other parameters unchanged.
- Sort results using model_count, chat_count, or name in asc or desc order.

### Pricing

$0.0045 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ai-models/cloud-vendors.json`](../../../catalog/models/ai-models/cloud-vendors.json) · Store page: https://www.sandbase.ai/model/ai-models/cloud-vendors
