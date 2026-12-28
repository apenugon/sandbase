# TypeSafe: Jev 1.16 API: pricing, parameters and code examples

`typesafe/jev-1.16` · LLM · TypeSafe · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/typesafe.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=typesafe%2Fjev-1.16#inspect)

**Price:** $0.042 input / $0 output per 1M tokens · **Modes:** sync

Jev 1.16 is the latest version of Jev, TypeSafe AI's flagship System One model, which makes structured decisions for software instead of generating text. Given a state and typed questions, it returns a chosen option, a rubric score, the probability that a statement is true or a bounding box, with confidence estimates that code can threshold. Compared with Jev 1.14 it is better at checking numbers, following the instruction hierarchy against injected text, tracking details in long context and reading images. It is TypeSafe's first long-term support model, with a guaranteed 24-month lifespan.

## Pricing

[Estimate text cost](https://sandbaseai.github.io/cli/text-cost/?model=typesafe%2Fjev-1.16&input=1000&output=200) · [估算文本费用](https://sandbaseai.github.io/cli/zh/text-cost/?model=typesafe%2Fjev-1.16&input=1000&output=200)

- Input **$0.042** / output **$0** per 1M tokens (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=typesafe%2Fjev-1.16#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=typesafe%2Fjev-1.16#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "typesafe/jev-1.16", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='typesafe/jev-1.16', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "typesafe/jev-1.16", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "typesafe/jev-1.16", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `decisions`
---
Machine-readable: [`catalog/models/typesafe/jev-1.16.json`](../../../catalog/models/typesafe/jev-1.16.json) · Store page: https://www.sandbase.ai/model/typesafe/jev-1.16
