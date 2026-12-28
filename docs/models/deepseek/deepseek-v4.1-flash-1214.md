# DeepSeek: DeepSeek V4.1 Flash 1214 API: pricing, parameters and code examples

`deepseek/deepseek-v4.1-flash-1214` · LLM · DeepSeek · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/deepseek.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=deepseek%2Fdeepseek-v4.1-flash-1214#inspect)

**Price:** $0.3 input / $1.2 output per 1M tokens · **Modes:** sync

DeepSeek V4.1 Flash 1214 is the December 14, 2026 checkpoint of DeepSeek V4.1 Flash, keeping the same 552B-parameter mixture-of-experts Causal Encoder-Decoder architecture and native visual understanding. It is tuned for coding agents and computer use: it can call independent tools in parallel within one turn, and DeepSeek reports large gains over the October 1017 checkpoint on agentic benchmarks such as Terminal-Bench. Use this model to pin the 1214 version.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=deepseek%2Fdeepseek-v4.1-flash-1214&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=deepseek%2Fdeepseek-v4.1-flash-1214&input=1000&output=200)

- Input **$0.3** / output **$1.2** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=deepseek%2Fdeepseek-v4.1-flash-1214#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=deepseek%2Fdeepseek-v4.1-flash-1214#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deepseek/deepseek-v4.1-flash-1214", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='deepseek/deepseek-v4.1-flash-1214', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "deepseek/deepseek-v4.1-flash-1214", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "deepseek/deepseek-v4.1-flash-1214", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `vision`, `reasoning`, `structured_output`, `function_calling`
## Details

DeepSeek V4.1 Flash is the smallest model in DeepSeek's V4.1 family, released in September 2026. It is a 552B-parameter mixture-of-experts model that reads text and images, reasons before it answers, and has a 1M-token context window with up to 384K output tokens. DeepSeek positions it for agentic coding and long-context work.

### When to use it

- Coding agents that read large parts of a repository.
- Long-document question answering and summarization.
- Screenshots and diagrams combined with text in one request.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="deepseek/deepseek-v4.1-flash",
    messages=[{"role": "user", "content": "Explain what an API gateway does."}],
    max_tokens=512,
)
print(resp.choices[0].message.content)
```

### What works on SandBase

Checked with real calls through SandBase on October 28, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A two-sentence answer used 79 reasoning tokens. `reasoning_effort` is accepted. |

### Limits and parameters

- Context window: 1,048,576 tokens.
- Maximum output: 384,000 tokens per request (`max_tokens`).
- The request schema accepts `temperature`, `top_p`, `top_k`, `frequency_penalty`, `presence_penalty`, `seed` and `stop`.
- Leave room in `max_tokens` for reasoning tokens.

### Example response

Real response to "In two sentences, explain what an API gateway does." through Chat Completions, trimmed.

```json
{
  "id": "7466ca35-539…",
  "object": "chat.completion",
  "model": "deepseek/deepseek-v4.1-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "An API gateway is a single entry point that receives client requests and routes them to the appropriate backend services. It also handles cross-cutting…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 127,
    "completion_tokens_details": {
      "reasoning_tokens": 79
    },
    "prompt_tokens": 41,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 168
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.30 |
| Output | $1.20 |
| Cached input (read) | $0.006 |

Reasoning tokens are part of `completion_tokens` and are billed at the output price.

### Related models

- [DeepSeek V4 Pro](/models/deepseek/deepseek-v4-pro): DeepSeek's larger V4 model.
- [DeepSeek V4 Flash](/models/deepseek/deepseek-v4-flash): the previous Flash generation.
- [DeepSeek V3](/models/deepseek/deepseek-chat): DeepSeek V3, without reasoning or image input.

---
Machine-readable: [`catalog/models/deepseek/deepseek-v4.1-flash-1214.json`](../../../catalog/models/deepseek/deepseek-v4.1-flash-1214.json) · Store page: https://www.sandbase.ai/model/deepseek/deepseek-v4.1-flash-1214
