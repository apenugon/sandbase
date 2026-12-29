# DataForSEO Gemini LLM Response API: pricing, parameters and code examples

`dataforseo/v3/ai_optimization/gemini/llm_responses/live` · data API · DataForSEO · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../../../../docs/platforms/dataforseo.md) · [Browse by type](../../../../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=dataforseo%2Fv3%2Fai_optimization%2Fgemini%2Fllm_responses%2Flive#inspect)

**Price:** variable (reference: $0.001105) · **Modes:** sync

Ask Gemini a prompt and get its answer with token usage, for AI visibility checks.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.001105**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fai_optimization%2Fgemini%2Fllm_responses%2Flive#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=dataforseo%2Fv3%2Fai_optimization%2Fgemini%2Fllm_responses%2Flive#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dataforseo/v3/ai_optimization/gemini/llm_responses/live", "user_prompt": "best running shoes 2026", "model_name": "gemini-2.5-flash", "max_output_tokens": 200}'
```

**Python** ([sdk/python](../../../../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('dataforseo/v3/ai_optimization/gemini/llm_responses/live', {'user_prompt': 'best running shoes 2026', 'model_name': 'gemini-2.5-flash', 'max_output_tokens': 200})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("dataforseo/v3/ai_optimization/gemini/llm_responses/live", {
  "user_prompt": "best running shoes 2026",
  "model_name": "gemini-2.5-flash",
  "max_output_tokens": 200
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "dataforseo/v3/ai_optimization/gemini/llm_responses/live", sandbase.Params{
		"user_prompt": "best running shoes 2026",
		"model_name": "gemini-2.5-flash",
		"max_output_tokens": 200,
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/dataforseo/v3/ai_optimization/gemini/llm_responses/live` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `model_name` | string |  | Model name from the vendor's model list.  |
| `web_search` | string |  | Optional: let the model search the web (where supported).  |
| `user_prompt` | string |  | The prompt to send.  |
| `system_message` | string |  | Optional system instruction.  |
| `max_output_tokens` | integer |  | Optional cap on answer length; longer answers cost more.  |

## Details

Ask Gemini a prompt and get its answer with token usage, for AI visibility checks.

Request fields follow the official DataForSEO `/v3/ai_optimization/gemini/llm_responses/live` task schema (one task per call). The response is DataForSEO's original JSON; results are in `tasks[].result`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/dataforseo/v3/ai_optimization/gemini/llm_responses/live" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_prompt": "best running shoes 2026", "model_name": "gemini-2.5-flash", "max_output_tokens": 200}'
```

### Parameters

The JSON body is forwarded to the upstream endpoint. Main fields:

| Name | Description |
|---|---|
| `user_prompt` | The prompt to send. |
| `model_name` | Model name from the vendor's model list. |
| `max_output_tokens` | Optional cap on answer length; longer answers cost more. |
| `system_message` | Optional system instruction. |
| `web_search` | Optional: let the model search the web (where supported). |

### Reference

- Official docs: https://docs.dataforseo.com/v3/ai_optimization/gemini/llm_responses/live/

### Pricing

Billed at the actual cost of each call, about $0.001105 for the request above. The cost grows with the number of rows, targets or tokens a call returns. Failed calls are not charged. Searches with no results are billed at their actual cost.

---
Machine-readable: [`catalog/models/dataforseo/v3/ai_optimization/gemini/llm_responses/live.json`](../../../../../../../catalog/models/dataforseo/v3/ai_optimization/gemini/llm_responses/live.json) · Store page: https://www.sandbase.ai/model/dataforseo/v3/ai_optimization/gemini/llm_responses/live
