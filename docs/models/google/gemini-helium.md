# Google: Gemini Helium API: pricing, parameters and code examples

`google/gemini-helium` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-helium#inspect)

**Price:** $1.5 input / $7.5 output per 1M tokens · **Modes:** sync

Gemini Helium is Google's high-efficiency Gemini model and the successor to Gemini 4 Hydrogen, released on December 18, 2026. It accepts text, image, video, audio and PDF input with a 1M-token context window and generates text. It supports adjustable reasoning effort, function calling, structured output and Google Search grounding, for high-throughput agentic workflows, coding and routing at low cost and latency.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=google%2Fgemini-helium&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=google%2Fgemini-helium&input=1000&output=200)

- Input **$1.5** / output **$7.5** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-helium#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-helium#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-helium", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-helium', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-helium", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "google/gemini-helium", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
---
Machine-readable: [`catalog/models/google/gemini-helium.json`](../../../catalog/models/google/gemini-helium.json) · Store page: https://www.sandbase.ai/model/google/gemini-helium
