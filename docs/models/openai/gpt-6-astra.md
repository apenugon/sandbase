# OpenAI: GPT-6 Astra API: pricing, parameters and code examples

`openai/gpt-6-astra` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openai.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6-astra#inspect)

**Price:** Base tier · $10 input / $50 output per 1M tokens · see input thresholds below · **Modes:** sync

GPT-6 Astra is OpenAI's flagship GPT-6 reasoning model, described by OpenAI as its most capable model for the most demanding work, with text and image input. OpenAI recommends it for complex reasoning, coding, computer use, research and document creation, including multi-step workflows across code, browsers and professional software. It is the top tier above GPT-6.1 Sol and GPT-6 Luna; choose it when quality matters most, or the Astra Pro variant for the hardest requests.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=openai%2Fgpt-6-astra&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=openai%2Fgpt-6-astra&input=1000&output=200)

For uncached text, the input length selects one rate for the entire request.

| Input tokens from (inclusive) | USD per 1M input tokens | USD per 1M output tokens |
|---:|---:|---:|
| 0 | 10 | 50 |
| 272,000 | 20 | 75 |

- cache read multiplier: 0.1
- cache write multiplier: 1.25

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-6-astra#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-6-astra#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6-astra", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6-astra', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6-astra", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "openai/gpt-6-astra", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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

GPT-6 Astra is the flagship of OpenAI's GPT-6 family, released on September 3, 2026 as the successor to the GPT-5.6 models, with GPT-6 Sol and GPT-6 Luna following as lower-cost tiers. OpenAI introduced it as "the world's most intelligent and aligned model" and says it is "the best model for software engineering to date." The API docs describe it as "a reasoning model for complex coding and professional work."

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | September 3, 2026 |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | April 30, 2026 |
| Thinking | `reasoning.effort`: `low`, `medium`, `high`, `xhigh`, `max`; `none` is not supported |
| Vendor model ID | `gpt-6-astra` |

### Key capabilities

These points come from OpenAI's GPT-6 Astra announcement, its safety overview and the GPT-6 Astra model page.

- **Computer use.** OpenAI calls it "the world's best computer use model" and reports 72.6% on OSWorld 2.0 offline (GPT-5.6 Sol: 65.7%) and 92.7% on ScreenSpot-Pro (GPT-5.6 Sol: 76.9%).
- **Software engineering.** OpenAI reports 57.9% on Terminal-Bench 4.0 (GPT-5.6 Sol: 37.3%) and 74.1% on DeepSWE v1.1 (GPT-5.6 Sol: 72.7%), and shows long Codex sessions as a target use.
- **Science and math.** OpenAI reports 97.6% on FrontierMath Tier 4 (GPT-5.6 Sol: 83.0%) and 96.0% on GPQA Diamond.
- **Long context and abstract reasoning.** OpenAI reports 96.3% on MRCR at 512K to 1M tokens (GPT-5.6 Sol: 73.8%) and 99.9% on ARC-AGI-3 with a modified Responses API harness (GPT-5.6 Sol: 7.8%).
- **Critical cyber capability with added safeguards.** OpenAI says Astra is its first model to reach the Critical cybersecurity level in its Preparedness Framework. It is aimed at defensive work such as secure code review and patching, refuses proof-of-concept exploit requests, and runs with misalignment monitoring on tool-using inference.

### When to use it

- Complex coding and professional work, the use OpenAI names on the model page.
- Computer-use agents for forms, CRM updates, calendars, research and frontend QA.
- Professional documents, slides and spreadsheets that follow your templates.
- Defensive security work such as secure code review and patching.
- For lower cost at near-Astra quality, OpenAI points to the Sol tier, and the newer GPT-6.2 Astra is now available as the updated flagship.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6-astra",
    messages=[{"role": "user", "content": "Review this login handler for security issues and suggest fixes: it builds the SQL query by concatenating the user-supplied login fields into the query string."}],
    max_tokens=1024,
)
print(resp.choices[0].message.content)
```

The request schema accepts `seed`. Leave room in `max_tokens` for reasoning tokens.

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

Real response to "In three sentences, explain to a developer why storing passwords with a fast hash like SHA-256 is unsafe and what to use instead." through Chat Completions, trimmed.

```json
{
  "id": "c169b2fd-d88d…",
  "object": "chat.completion",
  "model": "openai/gpt-6-astra",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Fast hashes like SHA-256 let attackers test billions of password guesses per second on suitable hardware if your password database is stolen, making weak or…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 95,
    "completion_tokens_details": {
      "reasoning_tokens": 0
    },
    "prompt_tokens": 33,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 128
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $10.00 |
| Output | $50.00 |
| Cached input (read) | $1.00 |
| Cache write, 5-minute | $12.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6 Astra Pro](/models/openai/gpt-6-astra-pro): the same Astra model in pro reasoning mode, for the hardest single requests
- [GPT-6.2 Astra](/models/openai/gpt-6.2-astra): the newer Astra flagship from the GPT-6.2 series
- [GPT-6.1 Sol](/models/openai/gpt-6.1-sol): OpenAI's middle tier, close to Astra on many tasks at a lower price

---
Machine-readable: [`catalog/models/openai/gpt-6-astra.json`](../../../catalog/models/openai/gpt-6-astra.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6-astra
