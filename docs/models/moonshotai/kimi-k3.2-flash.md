# MoonshotAI: Kimi K3.2 Flash API: pricing, parameters and code examples

`moonshotai/kimi-k3.2-flash` · LLM · Moonshotai · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/moonshotai.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=moonshotai%2Fkimi-k3.2-flash#inspect)

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

Kimi K3.2 Flash is Moonshot AI's first Flash-tier model, a fast and low-cost multimodal reasoning model with a 1M-token context window. It accepts text, image and video input, always runs in thinking mode, and is built for high-volume, latency-sensitive work such as agent sub-tasks, batch processing and tool calling.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=moonshotai%2Fkimi-k3.2-flash&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=moonshotai%2Fkimi-k3.2-flash&input=1000&output=200)

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02
- cache write multiplier: 1

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=moonshotai%2Fkimi-k3.2-flash#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=moonshotai%2Fkimi-k3.2-flash#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "moonshotai/kimi-k3.2-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='moonshotai/kimi-k3.2-flash', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "moonshotai/kimi-k3.2-flash", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "moonshotai/kimi-k3.2-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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
Machine-readable: [`catalog/models/moonshotai/kimi-k3.2-flash.json`](../../../catalog/models/moonshotai/kimi-k3.2-flash.json) · Store page: https://www.sandbase.ai/model/moonshotai/kimi-k3.2-flash
