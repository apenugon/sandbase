# OpenAI: GPT-6.2 Sol Pro API: pricing, parameters and code examples

`openai/gpt-6.2-sol-pro` · LLM · OpenAI · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/openai.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openai%2Fgpt-6.2-sol-pro#inspect)

**Price:** Base tier · $2 input / $10 output per 1M tokens · see input thresholds below · **Modes:** sync

GPT-6.2 Sol Pro is the same GPT-6.2 Sol model served in OpenAI's pro reasoning mode rather than as different weights. Pro mode spends more model work on each request before returning a single final answer, which can improve reliability on difficult tasks such as complex optimization, code review and deep analysis. It increases latency and token usage, so standard GPT-6.2 Sol remains the default for routine work.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=openai%2Fgpt-6.2-sol-pro&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=openai%2Fgpt-6.2-sol-pro&input=1000&output=200)

For uncached text, the input length selects one rate for the entire request.

| Input tokens from (inclusive) | USD per 1M input tokens | USD per 1M output tokens |
|---:|---:|---:|
| 0 | 2 | 10 |
| 272,000 | 4 | 15 |

- cache read multiplier: 0.05
- cache write multiplier: 1.25

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-6.2-sol-pro#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openai%2Fgpt-6.2-sol-pro#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openai/gpt-6.2-sol-pro", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='openai/gpt-6.2-sol-pro', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "openai/gpt-6.2-sol-pro", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "openai/gpt-6.2-sol-pro", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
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

GPT-6.2 Sol Pro is GPT-6.2 Sol run in OpenAI's pro reasoning mode through `reasoning.mode: "pro"` in the Responses API. GPT-6.2 Sol, released on November 17, 2026, is what OpenAI calls its "go-to model for everyday work, from coding to powering agents at scale." OpenAI's reasoning guide uses `gpt-6.2-sol` with `"mode": "pro"` as its pro-mode example, and its deprecations page names this setup as the replacement for older pro models.

### Model specs

| Spec | Value |
|---|---|
| Developer | OpenAI |
| Released | November 17, 2026 (GPT-6.2 Sol) |
| Input | Text, images |
| Output | Text |
| Context window | 1,050,000 tokens |
| Max output | 128,000 tokens per request (`max_tokens`) |
| Knowledge cutoff | June 1, 2026 |
| Thinking | Pro reasoning mode (`reasoning.mode: "pro"`, Responses API) with `reasoning.effort`; effort `none` is rejected |
| Vendor model ID | `gpt-6.2-sol` with `reasoning.mode: "pro"` |

### Key capabilities

These points come from OpenAI's model docs, reasoning-mode guide and the GPT-6.2 Astra and Sol announcement.

- **OpenAI's named successor to older pro models.** The deprecations page lists `gpt-6.2-sol` with `reasoning.mode: pro` as the replacement for `gpt-5-pro` and `o3-pro`, which shut down on December 11, 2026.
- **Pro mode at Sol's prices.** Pro-mode tokens are billed at GPT-6.2 Sol's standard rates, which OpenAI kept the same as GPT-6.1 Sol's.
- **Close to Astra on code.** On Cognition's FrontierCode 2.0, OpenAI says GPT-6.2 Sol comes within 0.5 points of GPT-6.2 Astra at about one-fifth of the cost (both at max effort). It also gains 5.3 points over GPT-6.1 Sol on GDPval v2. These are model results, not pro-mode results.
- **Effort is a separate dial.** OpenAI says mode and effort are independent and suggests starting pro mode with the same effort as your standard-mode baseline, then comparing both on real tasks.

### When to use it

- Moving `o3-pro` or `gpt-5-pro` workloads before their shutdown, as OpenAI recommends.
- Reviewing migration plans, architecture changes or risky pull requests where a missed issue is costly.
- Multi-step analysis that needs a single careful answer but not Astra's price.
- For routine or latency-sensitive calls, OpenAI recommends standard mode, so use GPT-6.2 Sol; for the hardest projects, GPT-6.2 Astra Pro.

### Call it

The model works on Chat Completions (`/v1/chat/completions`).

```python
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key="$SANDBASE_API_KEY")

resp = client.chat.completions.create(
    model="openai/gpt-6.2-sol-pro",
    messages=[{"role": "user", "content": "Review this migration plan and list the two riskiest steps with a mitigation for each: rename the users table, deploy new code, then backfill emails in a single UPDATE."}],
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
| Reasoning | Yes | Off at `reasoning_effort: "low"`; at `high` a short logic puzzle used 14 reasoning tokens. |

### Example response

Real response to "You have a 3-liter jug, a 5-liter jug and unlimited water. List the shortest sequence of steps to measure exactly 4 liters, one step per line." through Chat Completions, trimmed.

```json
{
  "id": "0ac70ccf-6f94…",
  "object": "chat.completion",
  "model": "openai/gpt-6.2-sol-pro",
  "choices": [
    {
      "index": 0,
      "finish_reason": "stop",
      "message": {
        "role": "assistant",
        "content": "Fill the 5-liter jug.\nPour from the 5-liter jug into the 3-liter jug until the 3-liter jug is full.\nEmpty the 3-liter jug.\nPour the remaining 2 liters from the…"
      }
    }
  ],
  "usage": {
    "completion_tokens": 236,
    "completion_tokens_details": {
      "reasoning_tokens": 18
    },
    "prompt_tokens": 1919,
    "prompt_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 0
    },
    "total_tokens": 2155
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $2.00 |
| Output | $10.00 |
| Cached input (read) | $0.10 |
| Cache write, 5-minute | $2.50 |

Reasoning tokens are part of the output count and are billed at the output price.

### Related models

- [GPT-6.2 Sol](/models/openai/gpt-6.2-sol): the same model in standard mode for routine work.
- [GPT-6.2 Astra Pro](/models/openai/gpt-6.2-astra-pro): pro mode on OpenAI's frontier tier for the hardest tasks.
- [GPT-6.1 Sol Pro](/models/openai/gpt-6.1-sol-pro): the previous Sol in pro mode, at the same token prices.

---
Machine-readable: [`catalog/models/openai/gpt-6.2-sol-pro.json`](../../../catalog/models/openai/gpt-6.2-sol-pro.json) · Store page: https://www.sandbase.ai/model/openai/gpt-6.2-sol-pro
