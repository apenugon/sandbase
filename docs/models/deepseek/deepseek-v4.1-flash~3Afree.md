# DeepSeek: DeepSeek V4.1 Flash (free) API: pricing, parameters and code examples

`deepseek/deepseek-v4.1-flash:free` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deepseek.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree#inspect)

**Price:** $0 input / $0 output per 1M tokens · **Modes:** sync

**Free model eligibility.** Keep the exact `:free` suffix. Removing it can select a paid model. Check workspace eligibility and usage limits before calling.

[Preview offline and troubleshoot HTTP 402](../../../docs/guides/free-chat.md#flash) · [离线预览与 HTTP 402 排查](../../../docs/guides/free-chat.zh-CN.md#flash)

DeepSeek V4.1 Flash is the smallest model in DeepSeek's V4.1 architecture family, released in September 2026 with native visual understanding. It is a 552B-parameter mixture-of-experts model using a Causal Encoder-Decoder design that activates 8B parameters for input and 16B for output, with a KV cache about a quarter the size of the previous Flash generation. DeepSeek positions it for agentic coding and long-context work and reports it ahead of V4 Pro, replacing V4 Flash and V4 Flash Vision Exp on its API.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree&input=1000&output=200)

- Input **$0** / output **$0** per 1M tokens (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deepseek%2Fdeepseek-v4.1-flash%3Afree#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4.1-flash:free", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4.1-flash:free', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4.1-flash:free", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "deepseek/deepseek-v4.1-flash:free", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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
Machine-readable: [`catalog/models/deepseek/deepseek-v4.1-flash~3Afree.json`](../../../catalog/models/deepseek/deepseek-v4.1-flash~3Afree.json) · Store page: https://www.sandbase.ai/models/deepseek/deepseek-v4.1-flash-free
