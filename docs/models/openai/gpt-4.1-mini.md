# OpenAI: GPT-4.1 Mini API: pricing, parameters and code examples

`openai/gpt-4.1-mini` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openai.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-4.1-mini#inspect)

**Price:** $0.4 input / $1.6 output per 1M tokens · **Modes:** sync

GPT-4.1 mini is the smaller, faster tier of OpenAI's GPT-4.1 series, released in April 2025 as a non-reasoning model that accepts text and images and returns text. OpenAI describes it as strong at instruction following and tool calling, with the same 1M-token context window as GPT-4.1 and lower latency. It suits interactive apps, chat and agent tool calls where responsiveness matters more than the extra depth of full GPT-4.1.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=openai%2Fgpt-4.1-mini&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=openai%2Fgpt-4.1-mini&input=1000&output=200)

- Input **$0.4** / output **$1.6** per 1M tokens (USD)
- cache read multiplier: 0.25

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-4.1-mini#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-4.1-mini#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-4.1-mini", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-4.1-mini', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-4.1-mini", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "openai/gpt-4.1-mini", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `vision`, `structured_output`, `function_calling`
## Details

GPT-4.1 mini is the smaller, faster model in OpenAI's GPT-4.1 series, released on April 14, 2025 alongside GPT-4.1 and GPT-4.1 nano. It is a non-reasoning model that OpenAI says "excels at instruction following and tool calling" with "low latency without a reasoning step." At launch OpenAI said it "matches or exceeds GPT-4o in intelligence evals while reducing latency by nearly half and reducing cost by 83%."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | April 14, 2025 |
| Status | Deprecated; OpenAI recommends starting with GPT-5 mini for more complex tasks |
| Input | Text, images |
| Output | Text |
| Context window | 1,047,576 tokens |
| Max output | 32,768 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2024 |
| Thinking | None (non-reasoning model) |
| Vendor model ID | `gpt-4.1-mini` (snapshot `gpt-4.1-mini-2025-04-14`) |

### Key capabilities

These points come from OpenAI's GPT-4.1 announcement and the GPT-4.1 mini model docs.

- **Instruction following.** OpenAI reports 84.1% on IFEval (GPT-4o: 81.0%) and 35.8% on Scale's MultiChallenge (GPT-4o: 27.8%).
- **1M-token context.** It shares GPT-4.1's context window of about 1M tokens. On OpenAI-MRCR with 2 needles it scored 47.2% at 128K (GPT-4o: 31.9%) and 33.3% at 1M.
- **Image understanding.** OpenAI says it often beats GPT-4o on image benchmarks, with 72.7% on MMMU (GPT-4o: 68.7%) and 73.1% on MathVista (GPT-4o: 61.4%).
- **Where it trails GPT-4o.** OpenAI's own tables show it behind GPT-4o on SWE-bench Verified (23.6% vs 33.2%), ComplexFuncBench (49.3% vs 66.5%) and Multilingual MMLU (78.5% vs 81.4%).

### When to use it

- Interactive apps and chat where a fast first token matters more than step-by-step reasoning.
- Tool calls and strict-format outputs that depend on following instructions closely.
- Reading long documents or large inputs within its 1M-token window at a lower cost than full GPT-4.1.
- For more complex tasks, OpenAI's model page recommends GPT-5 mini.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-4.1-mini",
    messages=[{"role": "user", "content": "Extract the company name, invoice number and total from this text: \"Acme Ltd, invoice INV-2041, amount due $1,280.00\"."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p` and `seed`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | No | It is not a reasoning model; `reasoning_tokens` is always 0. |

### Example response

Real response to "List exactly three common houseplants that tolerate low light. Reply as a single comma-separated line with no other text." through Chat Completions, trimmed.

```json
{
  "id": "1e1bcd1f-f8d5…",
  "object": "chat.completion",
  "model": "openai/gpt-4.1-mini",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Snake plant, ZZ plant, Pothos"
      }
    }
  ],
  "usage": {
    "completion_tokens": 9,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 30,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 39
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.40 |
| Output | $1.60 |
| Cached input (read) | $0.10 |

### Related models

- [GPT-4.1](/models/openai/gpt-4.1): the full-size GPT-4.1, stronger on coding at higher latency and cost
- [GPT-4.1 Nano](/models/openai/gpt-4.1-nano): the smallest, cheapest GPT-4.1 tier for classification and autocomplete
- [GPT-5 Mini](/models/openai/gpt-5-mini): the reasoning model OpenAI recommends for more complex tasks

---
Machine-readable: [`catalog/models/openai/gpt-4.1-mini.json`](../../../catalog/models/openai/gpt-4.1-mini.json) · Store page: https://www.sandbase.ai/model/openai/gpt-4.1-mini
