# Google: Gemini 3.1 Flash Lite Preview API: pricing, parameters and code examples

`google/gemini-3.1-flash-lite-preview` · LLM · Google · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google%2Fgemini-3.1-flash-lite-preview#inspect)

**Price:** $0.25 input / $1.5 output per 1M tokens · **Modes:** sync

Gemini 3.1 Flash Lite Preview is Google's high-efficiency model optimized for high-volume use cases. It outperforms Gemini 2.5 Flash Lite on overall quality and approaches Gemini 2.5 Flash performance across key capabilities. Improvements span audio input/ASR, RAG snippet ranking, translation, data extraction, and code completion. Supports full thinking levels (minimal, low, medium, high) for fine-grained cost/performance trade-offs. Priced at half the cost of Gemini 3 Flash.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=google%2Fgemini-3.1-flash-lite-preview&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=google%2Fgemini-3.1-flash-lite-preview&input=1000&output=200)

- Input **$0.25** / output **$1.5** per 1M tokens (USD)
- cache read multiplier: 0.1

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-3.1-flash-lite-preview#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google%2Fgemini-3.1-flash-lite-preview#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google/gemini-3.1-flash-lite-preview", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='google/gemini-3.1-flash-lite-preview', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "google/gemini-3.1-flash-lite-preview", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "google/gemini-3.1-flash-lite-preview", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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

Gemini 3.1 Flash-Lite Preview was the preview release of Google's Gemini 3.1 Flash-Lite, launched on March 3, 2026. Google introduced it as "our fastest and most cost-efficient Gemini 3 series model", "built for high-volume developer workloads at scale." Google shut down the `gemini-3.1-flash-lite-preview` endpoint on May 25, 2026 and names the stable Gemini 3.1 Flash-Lite as its replacement.

### Model specs

| Spec | Value |
|---|---|
| Developer | Google DeepMind |
| Released | March 3, 2026 |
| Status | Preview, shut down by Google on May 25, 2026; replacement Gemini 3.1 Flash-Lite |
| Based on | Gemini 3 Pro |
| Input | Text, images, audio, video, PDF |
| Output | Text |
| Context window | 1,048,576 tokens |
| Max output | 65,536 tokens per request (`max_tokens`) |
| Thinking | Adjustable thinking levels |
| Vendor model ID | `gemini-3.1-flash-lite-preview` |

### Key capabilities

These points come from Google's preview announcement and the Gemini 3.1 Flash-Lite model card published the same day.

- **Speed over 2.5 Flash.** Google reported 2.5x faster time to first answer token and 45% higher output speed than Gemini 2.5 Flash, per Artificial Analysis.
- **Reasoning and multimodal scores.** 86.9% on GPQA Diamond, 76.8% on MMMU-Pro and an Arena Elo of 1432 at launch.
- **Adjustable thinking.** Google said developers could choose how much the model reasons per task, to manage high-frequency workloads.

### When to use it

- Reproducing results from integrations built during the preview period.
- Google's preview examples: high-volume translation and content moderation, plus UI and dashboard generation.
- For any live use, Gemini 3.1 Flash-Lite, the stable version Google lists as the replacement, or the newer Gemini 3.5 Flash-Lite.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="google/gemini-3.1-flash-lite-preview",
    messages=[{"role": "user", "content": "Moderate these ten user comments and flag any that contain harassment, with a one-word reason for each flag."}],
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
| Reasoning | Not visible | `reasoning_effort` is accepted, but `reasoning_tokens` was 0 on every call, including a harder math question at `high`, and no reasoning text is returned. |

### Example response

Real response to "Is this comment harassment, yes or no, with a three-word reason: 'Nobody asked for your opinion, go away.'" through Chat Completions, trimmed.

```json
{
  "id": "c7fa9c6c-1169…",
  "object": "chat.completion",
  "model": "google/gemini-3.1-flash-lite-preview",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "No. Rude, not harassment."
      }
    }
  ],
  "usage": {
    "completion_tokens": 7,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 26,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 33
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.25 |
| Output | $1.50 |
| Cached input (read) | $0.025 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [Gemini 3.1 Flash Lite](/models/google/gemini-3.1-flash-lite): the stable release that replaced this preview
- [Gemini 3.5 Flash Lite](/models/google/gemini-3.5-flash-lite): the newer Flash-Lite model Google recommends today
- [Gemini 2.5 Flash](/models/google/gemini-2.5-flash): the larger model Google benchmarked this preview against

---
Machine-readable: [`catalog/models/google/gemini-3.1-flash-lite-preview.json`](../../../catalog/models/google/gemini-3.1-flash-lite-preview.json) · Store page: https://www.sandbase.ai/model/google/gemini-3.1-flash-lite-preview
