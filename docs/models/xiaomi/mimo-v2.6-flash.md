# Xiaomi: MiMo-V2.6-Flash API: pricing, parameters and code examples

`xiaomi/mimo-v2.6-flash` · LLM · Xiaomi · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/xiaomi.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=xiaomi%2Fmimo-v2.6-flash#inspect)

**Price:** $0.14 input / $0.28 output per 1M tokens · **Modes:** sync

MiMo-V2.6-Flash is the efficiency tier of Xiaomi's open-source MiMo-V2.6 series, released in September 2026 as a natively omni-modal reasoning model that takes text, image, video and audio input and returns text. Xiaomi positions it as the balance of intelligence and efficiency for high-frequency calls and large-scale professional workflows, with a 1M-token context, tool calling and structured output. Xiaomi reports it surpasses MiMo-V2.5-Pro; choose MiMo-V2.6-Pro for the hardest tasks.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=xiaomi%2Fmimo-v2.6-flash&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=xiaomi%2Fmimo-v2.6-flash&input=1000&output=200)

- Input **$0.14** / output **$0.28** per 1M tokens (USD)
- cache read multiplier: 0.02

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=xiaomi%2Fmimo-v2.6-flash#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=xiaomi%2Fmimo-v2.6-flash#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xiaomi/mimo-v2.6-flash", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='xiaomi/mimo-v2.6-flash', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "xiaomi/mimo-v2.6-flash", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "xiaomi/mimo-v2.6-flash", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `vision`, `audio_input`, `reasoning`, `structured_output`, `function_calling`
## Details

MiMo-V2.6-Flash is the efficiency tier of Xiaomi's open-weight MiMo-V2.6 series, released on September 22, 2026 together with MiMo-V2.6-Pro. Xiaomi says it "strikes the best balance between intelligence, efficiency, and cost" and is "the best balance for high-frequency calls and large-scale tasks in professional workflows", and that it "has comprehensively outperformed MiMo-V2.5-Pro."

### Model specs

| Spec | Value |
|---|---|
| Developer | Xiaomi MiMo |
| Released | September 22, 2026 |
| Parameters / architecture | Sparse Mixture-of-Experts, 309B total and 15B active parameters; 256 routed experts with 8 active per token; 48 layers (39 sliding-window, 9 global attention) |
| Input | Text, images, video, audio |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 131,072 tokens per request (`max_tokens`) |
| Thinking | Deep thinking; can be turned off with `thinking: {"type": "disabled"}` |
| License | MIT (open weights) |
| Vendor model ID | `mimo-v2.6-flash` |

### Key capabilities

These points come from Xiaomi's MiMo-V2.6 announcement, the MiMo-V2.6-Flash model page and the Hugging Face model card.

- **Close to Pro on coding.** The model card lists 67.9 on DeepSWE v1.1 (MiMo-V2.6-Pro: 71.9, MiMo-V2.5-Pro: 19.0) and 87.6 on Terminal Bench 2.1 (Pro: 89.9).
- **Agent and computer use.** 80.8 on OSWorld-Verified and 73.6 on Toolathlon-Verified, a few points under Pro on each.
- **Token efficiency.** Xiaomi says it "matches leading Pro-tier models on real-world workflows, with superior token efficiency."
- **Harness-ready.** Xiaomi says it was "optimized on real harness environments" and is "drop-in ready for agent harnesses like MiMo Desktop."
- **Where it trails Pro.** Exploit-focused security tasks: 25.3 on ExploitBench against 47.9 for Pro, though it edges Pro on CyberGym (95.1 vs 94.0).

### When to use it

- High-frequency API calls and large batch jobs in professional workflows.
- Multi-agent setups and mixed-modality input within a 1M-token context.
- Coding agents in tools such as MiMo Desktop and Claude Code where cost per task matters.
- For the hardest tasks, including exploit development and complex long-horizon projects, Xiaomi positions MiMo-V2.6-Pro as the stronger choice.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="xiaomi/mimo-v2.6-flash",
    messages=[{"role": "user", "content": "Summarize the key decisions and open action items from this meeting transcript."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `frequency_penalty`, `presence_penalty` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 4 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Classify each support ticket as billing, bug or feature request and answer with one label per line: 1) 'I was charged twice this month.' 2) 'The export button does nothing on Safari.' 3) 'Could you add dark mode?'" through Chat Completions, trimmed.

```json
{
  "id": "dcea7f30-01d6…",
  "object": "chat.completion",
  "model": "xiaomi/mimo-v2.6-flash",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "billing\nbug\nfeature request"
      }
    }
  ],
  "usage": {
    "completion_tokens": 12,
    "completion_tokens_details": {
      "reasoning_tokens": 3
    },
    "prompt_tokens": 60,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 72
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.14 |
| Output | $0.28 |
| Cached input (read) | $0.0028 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [MiMo-V2.6-Pro](/models/xiaomi/mimo-v2.6-pro): the 1.02T-parameter flagship of the same series, stronger on security and the hardest agent tasks at a higher price
- [DeepSeek V4 Flash](/models/deepseek/deepseek-v4-flash): another low-cost flash tier with a 1M-token context, text-only rather than omni-modal
- [MiniMax M3.1 Flash](/models/minimax/minimax-m3.1-flash): a similar-tier efficiency model from another Chinese lab

---
Machine-readable: [`catalog/models/xiaomi/mimo-v2.6-flash.json`](../../../catalog/models/xiaomi/mimo-v2.6-flash.json) · Store page: https://www.sandbase.ai/model/xiaomi/mimo-v2.6-flash
