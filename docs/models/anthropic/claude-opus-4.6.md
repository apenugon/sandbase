# Anthropic: Claude Opus 4.6 API: pricing, parameters and code examples

`anthropic/claude-opus-4.6` · LLM · Anthropic · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/anthropic.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=anthropic%2Fclaude-opus-4.6#inspect)

**Price:** $5 input / $25 output per 1M tokens · **Modes:** sync

Opus 4.6 is Anthropic’s strongest model for coding and long-running professional tasks. It is built for agents that operate across entire workflows rather than single prompts, making it especially effective for large codebases, complex refactors, and multi-step debugging that unfolds over time. The model shows deeper contextual understanding, stronger problem decomposition, and greater reliability on hard engineering tasks than prior generations.

Beyond coding, Opus 4.6 excels at sustained knowledge work. It produces near-production-ready documents, plans, and analyses in a single pass, and maintains coherence across very long outputs and extended sessions. This makes it a strong default for tasks that require persistence, judgment, and follow-through, such as technical design, migration planning, and end-to-end project execution.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=anthropic%2Fclaude-opus-4.6&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=anthropic%2Fclaude-opus-4.6&input=1000&output=200)

- Input **$5** / output **$25** per 1M tokens (USD)
- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=anthropic%2Fclaude-opus-4.6#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=anthropic%2Fclaude-opus-4.6#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "anthropic/claude-opus-4.6", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='anthropic/claude-opus-4.6', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "anthropic/claude-opus-4.6", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "anthropic/claude-opus-4.6", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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

Claude Opus 4.6 is an Opus model in Anthropic's Claude 4 family, released on February 5, 2026 as the successor to Claude Opus 4.5 and now a legacy model replaced by Claude Opus 5.5. Anthropic said it "improves on its predecessor's coding skills" and "plans more carefully, sustains agentic tasks for longer." It was the first Opus model with a 1M-token context window and introduced adaptive thinking.

### Model specs

| Spec | Value |
|---|---|
| Developer | Anthropic |
| Released | February 5, 2026 |
| Status | Legacy; Anthropic suggests migrating to Claude Opus 5.5 |
| Input | Text, images |
| Output | Text |
| Context window | 1,000,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | May 2025 (reliable); training data through August 2025 |
| Thinking | Adaptive thinking (manual extended thinking deprecated); default effort `high`; levels `low`, `medium`, `high`, `max` |
| Vendor model ID | `claude-opus-4-6` |
| Retirement | Not sooner than February 5, 2027 |

### Key capabilities

These points come from Anthropic's announcement and the Claude Opus 4.6 model docs.

- **Knowledge work.** Anthropic says it beats GPT-5.2 by about 144 Elo and Opus 4.5 by 190 Elo on GDPval-AA, which covers finance, legal and similar tasks.
- **Long-context retrieval.** It scores 76% on the 8-needle 1M variant of MRCR v2, against 18.5% for Sonnet 4.5.
- **Agentic coding and search.** Anthropic reported the top score on Terminal-Bench 2.0 and on BrowseComp at launch.
- **Adaptive thinking and effort.** The model decides when to think; Anthropic suggests dropping effort from `high` to `medium` if it overthinks simple tasks.
- **Long outputs.** Up to 128K output tokens, so large deliverables fit in one request.

### When to use it

- Financial analysis, research, and work with documents, spreadsheets and presentations.
- Code review and debugging in large codebases.
- Retrieval across very long inputs where earlier models drifted.
- For new work, Anthropic recommends Claude Opus 5.5.

### Call it

The model works on Chat Completions (`/v1/chat/completions`) and on Anthropic's Messages API (`/v1/messages`). Use Messages for thinking and schema-constrained JSON.

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="anthropic/claude-opus-4.6",
    messages=[{"role": "user", "content": "From these three quarterly reports, find every place where reported revenue does not match the segment totals."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `temperature`, `top_p`, `top_k` and `stop`.

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Streaming | Yes | `stream: true`, with `usage` in the last chunk when `stream_options.include_usage` is set. |
| Tool calling | Yes | `tools` and `tool_choice`; returns `tool_calls`. |
| Structured output | Messages API | `output_config.format` with a JSON schema on `/v1/messages` returned valid JSON. `response_format` on Chat Completions is ignored and the model answers in prose. |
| Image input | Yes | `image_url` parts with an https URL or a `data:` URI. |
| Thinking | Messages API | Send `thinking: {"type": "adaptive"}` with `output_config: {"effort": "high"}` to `/v1/messages`. `reasoning_effort` on Chat Completions returns a 400 error. |

### Example response

Real response to "Segment revenues are 4.2, 3.1 and 2.9 million dollars, but the report states total revenue of 10.4 million. In two sentences, say whether the total matches and by how much it differs." through Chat Completions, trimmed.

```json
{
  "id": "4b5319b3-90a6…",
  "object": "chat.completion",
  "model": "anthropic/claude-opus-4.6",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "The segments sum to 10.2 million (4.2 + 3.1 + 2.9), which does not match the reported total of 10.4 million. The reported figure is overstated by 0.2 million,…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 87,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 60,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 147
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $5.00 |
| Output | $25.00 |
| Cached input (read) | $0.50 |
| Cache write, 5-minute | $6.25 |

Thinking tokens are part of the output count and are billed at the output price.

### Related models

- [Claude Opus 4.7](/models/anthropic/claude-opus-4.7): the successor with a new tokenizer, `xhigh` effort and higher-resolution vision
- [Claude Opus 4.5](/models/anthropic/claude-opus-4.5): the predecessor with a 200K window and manual extended thinking
- [Claude Sonnet 4.6](/models/anthropic/claude-sonnet-4.6): the Sonnet of the same generation at $3 / $15

---
Machine-readable: [`catalog/models/anthropic/claude-opus-4.6.json`](../../../catalog/models/anthropic/claude-opus-4.6.json) · Store page: https://www.sandbase.ai/model/anthropic/claude-opus-4.6
