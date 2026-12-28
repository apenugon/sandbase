# Anthropic: Claude Sonnet 5.6 API: pricing, parameters and code examples

`anthropic/claude-sonnet-5.6` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/anthropic.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=anthropic%2Fclaude-sonnet-5.6#inspect)

**Price:** $2 input / $10 output per 1M tokens · **Modes:** sync

Claude Sonnet 5.6 is Anthropic's Sonnet-class model for high-volume coding, agentic, and everyday knowledge work, succeeding Claude Sonnet 5.5. It supports text, image, and file inputs with text output, reasoning support and a 1M-token context window.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=anthropic%2Fclaude-sonnet-5.6&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=anthropic%2Fclaude-sonnet-5.6&input=1000&output=200)

- Input **$2** / output **$10** per 1M tokens (USD)
- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=anthropic%2Fclaude-sonnet-5.6#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=anthropic%2Fclaude-sonnet-5.6#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-sonnet-5.6", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-sonnet-5.6', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-sonnet-5.6", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "anthropic/claude-sonnet-5.6", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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
Machine-readable: [`catalog/models/anthropic/claude-sonnet-5.6.json`](../../../catalog/models/anthropic/claude-sonnet-5.6.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-sonnet-5.6
