# TypeSafe: Jev 1.13 API: pricing, parameters and code examples

`typesafe/jev-1.13` · LLM · TypeSafe · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/typesafe.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=typesafe%2Fjev-1.13#inspect)

**Price:** $0.042 input / $0 output per 1M tokens · **Modes:** sync

Jev 1.13 is a version of Jev, TypeSafe AI's flagship and first public System One model, which makes structured decisions for software instead of generating text. Given a state and typed questions, it returns a chosen option, a rubric score or the probability that a statement is true, with confidence estimates that code can threshold. TypeSafe positions it for automated decision points that software can branch on, sort or route with, with complex judgments split into atomic questions combined in code.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=typesafe%2Fjev-1.13&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=typesafe%2Fjev-1.13&input=1000&output=200)

- Input **$0.042** / output **$0** per 1M tokens (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=typesafe%2Fjev-1.13#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=typesafe%2Fjev-1.13#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "typesafe/jev-1.13", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='typesafe/jev-1.13', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "typesafe/jev-1.13", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "typesafe/jev-1.13", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `decisions`
## Details

Jev 1.13 is the previous version of Jev, TypeSafe's flagship System One model, which makes structured decisions instead of writing text. You send a state and typed questions, and Jev returns typed answers with probabilities that code can branch on, sort by or route with. TypeSafe has since released Jev 1.14, which adds Box questions and better multilingual support.

### Model specs

| Spec | Value |
|---|---|
| Developer | TypeSafe |
| Status | Previous version; Jev 1.14 is current |
| Input | A `state` (text, JSON or images) and typed `questions` |
| Output | Typed answers with probabilities and confidence. No generated text. |
| Context | 64K tokens per request (state plus all questions) and 32K per question; 262K for both with TypeSafe's long-context mode |
| Question types | Choice, Score, Noul (true/false probability). No Box. |

### Key capabilities

These points come from TypeSafe's documentation and changelog.

- **Three question types.** Choice picks an option from a list, Score places the state on an ordered rubric, and Noul gives the probability that a statement is true. Any mix can go in one request.
- **Parallel, isolated questions.** Questions are evaluated in parallel against the same state, so more questions barely change the response time.
- **Images and long context.** TypeSafe's 1.14 changelog says image input and long-context mode "also work on Jev 1.13."
- **No Box questions.** TypeSafe says "Box questions need Jev 1.14."

### When to use it

- Existing integrations tuned on Jev 1.13, where you want results that do not shift with a new release. TypeSafe notes that results "can change between Jev releases."
- Routing, rubric scoring and yes/no checks on text.
- For new work, or for locating objects in images, use [Jev 1.14](/models/typesafe/jev-1.14).

### Call it

Jev uses the Decisions API (`POST /v1/decisions`), not Chat Completions.

```bash
curl https://api.sandbase.ai/v1/decisions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "typesafe/jev-1.13",
    "state": "Support ticket: \"The mobile app logs me out every few minutes since the last update.\"",
    "questions": {
      "team": {"type": "choice", "instructions": "Which team should handle this message",
               "criteria": {"billing": "Charges, refunds or plans", "technical": "Bugs, crashes or outages", "sales": "Quotes or new accounts"}},
      "urgent": {"type": "noul", "instructions": "The writer asks for action within a day"}
    }
  }'
```

### What works on SandBase

Checked with real calls through SandBase on December 4, 2026.

| Feature | Works | Notes |
|---|---|---|
| Choice, Score and Noul | Yes | Mixed in one request; Choice and Score include `probabilities` and `confidence`. |
| Image input | Yes | An `image_url` part in `state` with a Noul question. |
| Box questions | No | Returns a 400 error, as TypeSafe documents for 1.13. |
| Streaming | No | The Decisions API returns one JSON response. |

### Example response

Real response to a Choice, Score and Noul request about the ticket "The mobile app logs me out every few minutes since the last update. I use it for work every day."

```json
{
  "answers": {
    "frustration": {
      "confidence": 0.62,
      "legend": {
        "0": "Calm",
        "1": "Annoyed",
        "2": "Very frustrated"
      },
      "probabilities": {
        "0": 0.01,
        "1": 0.75,
        "2": 0.24
      },
      "score": 1.23,
      "type": "score"
    },
    "team": {
      "choice": "technical",
      "confidence": 1,
      "probabilities": {
        "billing": 0,
        "sales": 0,
        "technical": 1
      },
      "type": "choice"
    },
    "urgent": {
      "noul": 0.3,
      "type": "noul"
    }
  },
  "id": "6701c580-eff3…",
  "model": "typesafe/jev-1.13",
  "usage": {
    "input_tokens": 413,
    "output_tokens": 70
  }
}
```

### Pricing

| Tokens | Price per 1M |
|---|---|
| Input | $0.042 |
| Output | Free |

### Related models

- [Jev 1.14](/models/typesafe/jev-1.14): the current Jev version, with Box questions and better multilingual support.

---
Machine-readable: [`catalog/models/typesafe/jev-1.13.json`](../../../catalog/models/typesafe/jev-1.13.json) · Store page: https://www.sandbase.ai/model/typesafe/jev-1.13
