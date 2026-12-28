# Tencent: Hy4.1 flash API: pricing, parameters and code examples

`tencent/hy4.1-flash` · LLM · Tencent · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/tencent.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=tencent%2Fhy4.1-flash#inspect)

**Price:** $0.07 input / $0.281 output per 1M tokens · **Modes:** sync

Hy4.1 flash is the updated cost-efficient tier of Tencent Hunyuan's Hy4 family, succeeding Hy4 flash at the same price, with open weights released alongside the API. It is a mixture-of-experts model with about 12B active parameters, accepts text and image input, has a context window of about 1M tokens, and supports reasoning, tool calling and structured output. It targets agent workflows, computer use, document processing and other high-volume tasks where the full Hy4 is not needed.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=tencent%2Fhy4.1-flash&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=tencent%2Fhy4.1-flash&input=1000&output=200)

- Input **$0.07** / output **$0.281** per 1M tokens (USD)
- cache read multiplier: 0.0429

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhy4.1-flash#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=tencent%2Fhy4.1-flash#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tencent/hy4.1-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='tencent/hy4.1-flash', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "tencent/hy4.1-flash", messages: [{ role: "user", content: "Hello" }] });
console.log(resp.choices[0].message.content);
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
	result, err := c.Chat(ctx, "tencent/hy4.1-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/tencent/hy4.1-flash.json`](../../../catalog/models/tencent/hy4.1-flash.json) · Store page: https://www.sandbase.ai/model/tencent/hy4.1-flash
