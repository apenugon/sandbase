# Z.ai: GLM 5.5 API: pricing, parameters and code examples

`z-ai/glm-5.5` · LLM · Z-Ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/z-ai.md) · [Browse by type](../../../docs/INDEX.md#llm) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=z-ai%2Fglm-5.5#inspect)

GLM 5.5 is listed on SandBase as an upcoming model in Z.ai's GLM series and is not yet available on SandBase. As of early October 2026, Z.ai has not officially announced GLM 5.5 or published its capabilities, specifications or release date. Specifications and pricing will be confirmed at launch, once Z.ai publishes official details.

## Pricing

- Price not published.

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/#shell) and [check authentication](https://sandbaseai.github.io/cli/api-key/#sdk) first. Choose one example. Live calls may use quota or credits.

OpenAI-compatible: any OpenAI SDK works with `base_url=https://api.sandbase.ai/v1`. Anthropic (`/v1/messages`) and Gemini (`/v1beta/models/...`) formats are also accepted.

**curl**

```bash
curl https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "z-ai/glm-5.5", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Python** · Install with `python3 -m pip install openai`.

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://api.sandbase.ai/v1", api_key=os.environ["SANDBASE_API_KEY"])
resp = client.chat.completions.create(model='z-ai/glm-5.5', messages=[{"role": "user", "content": "Hello"}])
print(resp.choices[0].message.content)
```

**TypeScript / JavaScript** · Install with `npm install openai` and save as `example.mjs`.

```js
import OpenAI from "openai";

const client = new OpenAI({ baseURL: "https://api.sandbase.ai/v1", apiKey: process.env.SANDBASE_API_KEY });
const resp = await client.chat.completions.create({ model: "z-ai/glm-5.5", messages: [{ role: "user", content: "Hello" }] });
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
	result, err := c.Chat(ctx, "z-ai/glm-5.5", []map[string]any{{"role": "user", "content": "Hello"}}, nil)
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```


Capabilities: `chat`, `reasoning`, `structured_output`, `function_calling`, `coming-soon`
---
Machine-readable: [`catalog/models/z-ai/glm-5.5.json`](../../../catalog/models/z-ai/glm-5.5.json) · Store page: https://www.sandbase.ai/model/z-ai/glm-5.5
