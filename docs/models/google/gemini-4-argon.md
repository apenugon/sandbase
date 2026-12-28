# Google: Gemini 4 Argon API: pricing, parameters and code examples

`google/gemini-4-argon` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-4-argon#inspect)

**Price:** $4 input / $20 output per 1M tokens · **Modes:** sync

Gemini 4 Argon is Google's flagship reasoning model and the first model of the Gemini 4 generation, generally available since October 13, 2026. Google trained it to keep context and precision across long, multi-step work such as complex software engineering, legal and financial research, and cybersecurity defense. It accepts text, image, video, audio and PDF input with a 1M-token context window, always reasons before answering with low, medium or high effort, and supports function calling and structured output.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=google%2Fgemini-4-argon&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=google%2Fgemini-4-argon&input=1000&output=200)

- Input **$4** / output **$20** per 1M tokens (USD)
- cache read multiplier: 0.05

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-4-argon#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-4-argon#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-4-argon", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-4-argon', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-4-argon", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "google/gemini-4-argon", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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

Gemini 4 Argon is the first model of Google's Gemini 4 generation, announced on September 30, 2026 for vetted cyber defenders and generally available from October 13, 2026. Google described it as "our next era of frontier intelligence" and "built to sustain deep reasoning across complex, long-horizon workflows." Google has since deprecated it: from December 15, 2026 Argon leaves AI Studio and Gemini API calls to `gemini-4-argon` are redirected to Gemini 4 Carbon at Carbon pricing.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | October 13, 2026 (general availability) |
| Status | Deprecated; calls reroute to Gemini 4 Carbon from December 15, 2026 |
| Parameters / architecture | Sparse mixture-of-experts transformer, not a fine-tune of a prior model |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Knowledge cutoff | March 2026 |
| Thinking | Always on; levels `low`, `medium` and `high` |
| Vendor model ID | `gemini-4-argon` |

### Key capabilities

These points come from Google's two Argon launch posts, the Gemini 4 Argon model card and the Gemini API model page.

- **Agentic software engineering.** The model card reports 77.9% on DeepSWE v1.1 and 91.9% on Vibe Code Bench; Google's examples include C/C++ to Rust migrations and a libgav1 decoder port that ran 2.7x faster.
- **Legal and financial knowledge work.** 65.4% on Vals Finance Agent v2 and 19.6% on Harvey's Legal Agent Benchmark, the top scores in the card's table.
- **Long context and video.** 84.2% on GraphWalks BFS at 256K to 1M tokens and 91.7% on LVBench.
- **Prompt injection resistance.** Google called it "our most resilient model yet against indirect prompt injections", with a 0.7% attack success rate on Gray Swan's benchmark.
- **Long output.** Google raised the output cap to 1M tokens through long decode, "up from the previous 64K tokens."

### When to use it

- Existing integrations that already target `gemini-4-argon` and need to keep running until the December 15, 2026 reroute.
- Comparing results against Gemini 4 Carbon, which shares its API schema and price.
- For new work, use Gemini 4 Carbon, Google's named replacement, or Gemini 4 Neon if you want faster responses.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-4-argon",
    messages=[{"role": "user", "content": "Review this C function for memory-safety bugs and sketch an equivalent safe Rust version."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `seed` and `stop`. Leave room in `max_tokens` for reasoning tokens.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Yes | `response_format: {"type": "json_schema", …}` with `strict: true` returned valid JSON. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Reasoning | By default | A short logic puzzle used 152 reasoning tokens. `reasoning_effort` is accepted, but `low` and `high` used about the same number. |

### Example response

Real response to "Name one memory-safety bug class that Rust's borrow checker prevents at compile time, and give a one-line C example of it." through Chat Completions, trimmed.

```json
{
  "id": "54688e66-7bdf…",
  "object": "chat.completion",
  "model": "google/gemini-4-argon",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "**Bug Class:** Use-After-Free (also known as a Dangling Pointer)\n\n**One-line C Example:**\n```c\nint *p = malloc(sizeof(int)); free(p); *p = 42; \n```"
      }
    }
  ],
  "usage": {
    "completion_tokens": 58,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 60,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 118
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $4.00 |
| Output | $20.00 |
| Cached input (read) | $0.20 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 4 Carbon](/models/google/gemini-4-carbon): Google's replacement for Argon, built on it and thinking longer
- [Gemini 4 Neon](/models/google/gemini-4-neon): Google's suggested migration target when speed matters more than depth
- [Gemini 3.8 Flash](/models/google/gemini-3.8-flash): the Gemini 3 Flash model Argon's cyber results were compared against

---
Machine-readable: [`catalog/models/google/gemini-4-argon.json`](../../../catalog/models/google/gemini-4-argon.json) · Store page: https://www.sandbase.ai/model/google/gemini-4-argon
